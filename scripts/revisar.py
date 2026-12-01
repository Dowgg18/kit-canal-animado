"""Folhas de revisão: 4 quadros de cada tomada (início, 1/3, 2/3, fim), 6 tomadas por folha.

Uso: python scripts/revisar.py public/ep/<id>/plano.json [saida/<id>.mp4]
Saída: saida/<id>/revisao/rev-01.jpg, rev-02.jpg...

Olhe TODAS as folhas antes de entregar. O que procurar está na skill revisar-e-entregar.
"""

import sys as _sys
_sys.stdout.reconfigure(encoding="utf-8")
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
LARG, ALT = 216, 384  # cada quadro em 1/5 do tamanho
POR_FOLHA = 6


def quadro(video, segundo, destino):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{segundo:.3f}", "-i", str(video), "-frames:v", "1",
                    "-vf", f"scale={LARG}:{ALT}", str(destino)], check=True)


def fonte(tam):
    for nome in ("arialbd.ttf", "DejaVuSans-Bold.ttf", "Arial Bold.ttf"):
        try:
            return ImageFont.truetype(nome, tam)
        except OSError:
            pass
    return ImageFont.load_default()


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    plano = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    video = Path(sys.argv[2]) if len(sys.argv) > 2 else RAIZ / "saida" / f"{plano['id']}.mp4"
    if not video.exists():
        sys.exit(f"Não achei {video}. Monte o episódio primeiro.")
    fps = plano["fps"]
    pasta = RAIZ / "saida" / plano["id"] / "revisao"
    pasta.mkdir(parents=True, exist_ok=True)
    f_titulo, f_texto = fonte(26), fonte(18)
    tomadas = plano["tomadas"]
    with tempfile.TemporaryDirectory() as tmp:
        for n_folha in range(0, len(tomadas), POR_FOLHA):
            grupo = tomadas[n_folha : n_folha + POR_FOLHA]
            folha = Image.new("RGB", (LARG * 4 + 300, (ALT + 10) * len(grupo)), "#15151c")
            d = ImageDraw.Draw(folha)
            for lin, tom in enumerate(grupo):
                ini = tom["inicio_quadro"] / fps
                dur = tom["quadros"] / fps
                for col, frac in enumerate((0.02, 1 / 3, 2 / 3, 0.97)):
                    arq = Path(tmp) / f"q{tom['id']}-{col}.png"
                    quadro(video, ini + dur * frac, arq)
                    folha.paste(Image.open(arq), (300 + col * LARG, lin * (ALT + 10)))
                y = lin * (ALT + 10) + 10
                d.text((12, y), f"TOMADA {tom['id']}", fill="#ffd23f", font=f_titulo)
                d.text((12, y + 36), f"{dur:.1f}s · {tom.get('camera', 'medio')}", fill="#cccccc", font=f_texto)
                texto = " / ".join(f["texto"] for f in tom["falas"])
                for i in range(0, min(len(texto), 220), 30):
                    d.text((12, y + 66 + (i // 30) * 22), texto[i : i + 30], fill="#ffffff", font=f_texto)
                if tom.get("na_tela"):
                    d.text((12, y + ALT - 60), ("tela: " + tom["na_tela"])[:60], fill="#7fe3ff", font=f_texto)
            destino = pasta / f"rev-{n_folha // POR_FOLHA + 1:02d}.jpg"
            folha.save(destino, quality=88)
            print("folha:", destino)
    print("REVISAO_OK")


main()
