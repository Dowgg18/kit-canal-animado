"""Gera as falas (edge-tts), o tempo de cada tomada e a abertura de boca quadro a quadro.

Uso: python scripts/preparar_episodio.py roteiros/episodios/<id>.json
Saída em public/ep/<id>/: fala-<tomada>-<n>.mp3 e plano.json (a linha do tempo que o Remotion e o Blender leem).

As vozes vêm dos personagens do canal.json. No fim mostra a conta que mais importa: palavras por segundo.
"""

import sys as _sys
_sys.stdout.reconfigure(encoding="utf-8")
import asyncio
import json
import re
import subprocess
import sys
from pathlib import Path

import edge_tts
import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
FPS = 24
RESPIRO = 0.12  # pausa depois da última fala de cada tomada
ENTRE_FALAS = 0.06


async def falar(texto, voz, destino):
    palavras = []
    com = edge_tts.Communicate(texto, voz["voz"], rate=voz.get("velocidade", "+10%"), pitch=voz.get("tom", "+0Hz"), boundary="WordBoundary")
    with destino.open("wb") as f:
        async for parte in com.stream():
            if parte["type"] == "audio":
                f.write(parte["data"])
            elif parte["type"] == "WordBoundary":
                ini = parte["offset"] / 1e7
                palavras.append({"p": parte["text"], "ini": round(ini, 3), "fim": round(ini + parte["duration"] / 1e7, 3)})
    return palavras


def envelope_boca(mp3: Path, palavras):
    """Abertura de boca (0..1) por quadro: volume da fala, zerado fora das palavras."""
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp3), "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    amostras = np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768
    por_quadro = 16000 // FPS
    n = len(amostras) // por_quadro
    if n == 0:
        return []
    rms = np.sqrt(np.mean(amostras[: n * por_quadro].reshape(n, por_quadro) ** 2, axis=1))
    abertura = np.clip(rms / (np.percentile(rms, 95) + 1e-6), 0, 1)
    falando = np.zeros(n, dtype=bool)
    for w in palavras:
        falando[int(w["ini"] * FPS) : int(w["fim"] * FPS) + 1] = True
    return [round(float(a), 2) if f else 0.0 for a, f in zip(abertura, falando)]


def frases(fala):
    """Uma fala por frase: o TTS põe ~0,65 s de pausa em cada ponto final; cortar entre frases tira essa pausa."""
    partes = [p for p in re.split(r"(?<=[^.][.?!])\s+", fala["texto"].strip()) if p]
    return [dict(fala, texto=p) for p in partes]


def carregar_canal(ep):
    arquivo = RAIZ / ep.get("canal", "canal.json")
    if not arquivo.exists():
        sys.exit(f"Não achei {arquivo.name}. Configure o canal primeiro (peça ao Claude: 'quero começar meu canal').")
    return json.loads(arquivo.read_text(encoding="utf-8"))


def garantir_sons(ep):
    pasta = RAIZ / "public" / "sons"
    faltando = {s["som"] for t in ep["tomadas"] for s in t.get("sfx", [])} | {"whoosh"}
    faltando = {s for s in faltando if not (pasta / f"{s}.wav").exists()}
    if faltando:
        subprocess.run([sys.executable, str(RAIZ / "scripts" / "sons.py")], check=True)
        ainda = {s for s in faltando if not (pasta / f"{s}.wav").exists()}
        if ainda:
            print(f"AVISO: sons sem arquivo em public/sons/: {', '.join(sorted(ainda))} (crie em scripts/sons.py ou ponha um .wav)")


async def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ep = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    canal = carregar_canal(ep)
    vozes = canal["personagens"]
    desconhecidos = {f["quem"] for t in ep["tomadas"] for f in t.get("falas", []) if f["quem"] not in vozes}
    desconhecidos |= {p["quem"] for t in ep["tomadas"] for p in t.get("personagens", []) if p["quem"] not in vozes}
    if desconhecidos:
        sys.exit(f"Personagens que não estão no canal.json: {', '.join(sorted(desconhecidos))}")
    garantir_sons(ep)

    pasta = RAIZ / "public" / "ep" / ep["id"]
    pasta.mkdir(parents=True, exist_ok=True)
    cache = {}
    ritmo = ep.get("ritmo", {})
    respiro, entre = ritmo.get("respiro", RESPIRO), ritmo.get("entre_falas", ENTRE_FALAS)
    t = 0.0
    total_palavras = 0
    longas = []
    tomadas = []
    for tom in ep["tomadas"]:
        falas = []
        cursor = 0.0
        for original in tom.get("falas", []):
            n = len(original["texto"].split())
            total_palavras += n
            if n > 12:
                longas.append((tom["id"], n))
        for i, fala in enumerate([f for original in tom.get("falas", []) for f in frases(original)]):
            chave = (fala["quem"], fala["texto"])
            arquivo = pasta / f"fala-{tom['id']:02d}-{i}.mp3"
            if chave in cache:  # fala repetida (loop): reaproveita o mesmo áudio
                origem, palavras = cache[chave]
                arquivo.write_bytes(origem.read_bytes())
            else:
                palavras = await falar(fala["texto"], vozes[fala["quem"]], arquivo)
                cache[chave] = (arquivo, palavras)
            cursor += fala.get("atraso", 0.0)
            # O edge-tts começa com um silêncio curto; recuar o início come esse silêncio entre falas.
            if falas and palavras:
                cursor = max(falas[-1]["inicio"] + falas[-1]["duracao"], cursor - palavras[0]["ini"])
            fim = palavras[-1]["fim"] if palavras else 1.0
            falas.append({
                "quem": fala["quem"], "texto": fala["texto"], "audio": f"ep/{ep['id']}/{arquivo.name}",
                "inicio": round(cursor, 3), "duracao": round(fim, 3), "palavras": palavras,
                "boca": envelope_boca(arquivo, palavras),
            })
            cursor += fim + entre
        fim_falas = cursor - (entre if falas else 0)
        duracao = max(tom.get("minimo", 0.0), fim_falas + respiro + tom.get("minimo_extra", 0.0), 0.8)
        quadros = int(round(duracao * FPS))
        # sfx com "em": "fim" entra quando a última fala da tomada acaba.
        sfx = [dict(x, em=round(fim_falas, 3) if x.get("em") == "fim" else x.get("em", 0)) for x in tom.get("sfx", [])]
        tomadas.append({**tom, "falas": falas, "sfx": sfx, "inicio_quadro": int(round(t * FPS)), "quadros": quadros})
        t += quadros / FPS
        print(f"tomada {tom['id']:2d}: {quadros / FPS:5.2f}s  {' | '.join(f['texto'] for f in falas)}")

    plano = {k: v for k, v in ep.items() if k not in ("tomadas", "canal")} | {
        "estilo": ep.get("estilo", canal.get("estilo", "2d")),
        "canal": canal,
        "fps": FPS,
        "quadros": int(round(t * FPS)),
        "tomadas": tomadas,
    }
    (pasta / "plano.json").write_text(json.dumps(plano, ensure_ascii=False, indent=1), encoding="utf-8")

    pps = total_palavras / t if t else 0
    print(f"\ntotal: {t:.1f}s em {len(tomadas)} tomadas ({t / max(1, len(tomadas)):.1f}s por tomada)")
    print(f"ritmo: {pps:.2f} palavras/s  {'OK' if pps >= 3.0 else 'LENTO: o alvo é 3,0 a 3,4 palavras/s (corte palavras ou acelere as vozes)'}")
    for tid, n in longas:
        print(f"AVISO: tomada {tid} tem uma fala de {n} palavras (máximo 12)")
    print(f"PLANO_OK {pasta / 'plano.json'}")


asyncio.run(main())
