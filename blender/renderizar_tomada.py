"""Monta e renderiza UMA tomada 3D a partir do plano.json.

Uso (o scripts/renderizar_3d.py chama isto para cada tomada):
  blender -b -P blender/renderizar_tomada.py -- public/ep/<id>/plano.json <n> [--rascunho] [--previa]

  --previa   3 quadros (início, meio, fim) em meia resolução: saida/ep/<id>/previa/tNN-*.png
  --rascunho meia resolução e menos amostras

Encenação própria do episódio: crie blender/encenacao_<id>.py (hífens viram _) com funções
  todas(ctx)       roda em toda tomada
  tomada_<n>(ctx)  roda só na tomada n
ctx tem: cena, colecao, tomada, plano, canal, bonecos {quem: Boneco}, camera, quadros, fps, kit (o módulo kit3d), raiz.
"""

import importlib.util
import json
import math
import shutil
import subprocess
import sys
from pathlib import Path

import bpy

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
sys.path.insert(0, str(AQUI))
import kit3d  # noqa: E402

args = sys.argv[sys.argv.index("--") + 1 :]
plano = json.loads(Path(args[0]).read_text(encoding="utf-8"))
tid = int(args[1])
previa = "--previa" in args
rascunho = "--rascunho" in args or previa
tomada = next(t for t in plano["tomadas"] if t["id"] == tid)
canal = plano["canal"]
fps = plano["fps"]
quadros = tomada["quadros"]

cena = kit3d.limpar_cena(fps=fps, rascunho=rascunho)
cena.frame_start, cena.frame_end = 0, quadros - 1
col = cena.collection
kit3d.cenario(cena, tomada.get("cenario", "liso"), canal, RAIZ, col)


def x_de(pos):
    return pos if isinstance(pos, (int, float)) else kit3d.POSICOES[pos or "centro"]


def suave(k):
    k = max(0.0, min(1.0, k))
    return k * k * (3 - 2 * k)


elenco = tomada.get("personagens", [])
bonecos = {}
for i, p in enumerate(elenco):
    bonecos[p["quem"]] = kit3d.Boneco(p["quem"], canal["personagens"][p["quem"]]["visual"], col)


def fala_em(t):
    for f in tomada["falas"]:
        if f["inicio"] <= t <= f["inicio"] + f["duracao"]:
            return f["quem"], (f["boca"][int((t - f["inicio"]) * fps)] if int((t - f["inicio"]) * fps) < len(f["boca"]) else 0.0)
    return None, 0.0


duracao = quadros / fps
for q in range(quadros):
    t = q / fps
    quem_fala, boca = fala_em(t)
    xs = {}
    andando = {}
    for p in elenco:
        x0 = x_de(p.get("pos"))
        if "para" in p:
            k = suave(t / (duracao * 0.85))
            xs[p["quem"]] = x0 + (x_de(p["para"]) - x0) * k
            andando[p["quem"]] = 0 < k < 1
        else:
            xs[p["quem"]] = x0
            andando[p["quem"]] = False
    for i, p in enumerate(elenco):
        b = bonecos[p["quem"]]
        fala = quem_fala == p["quem"]
        acao = p.get("acao") or ("andar" if andando[p["quem"]] else "falar" if fala else "parado")
        olhar = {"esquerda": -0.8, "direita": 0.8}.get(p.get("olhando"))
        if olhar is None and quem_fala and not fala and quem_fala in xs:
            olhar = math.copysign(0.7, xs[quem_fala] - xs[p["quem"]])
        kit3d.animar(b, q, t, acao, p.get("expressao", "neutro"), boca if fala else 0.0, xs[p["quem"]], olhar, semente=i * 1.3)

foco = tomada.get("foco") or (tomada["falas"][0]["quem"] if tomada["falas"] else None) or (elenco[0]["quem"] if elenco else None)
foco_p = next((p for p in elenco if p["quem"] == foco), elenco[0] if elenco else None)
alvo_x = x_de(foco_p.get("pos")) if foco_p else 0.0
altura = canal["personagens"][foco_p["quem"]]["visual"].get("altura", 1.0) if foco_p else 1.0
cam = kit3d.camera(cena, col, tomada.get("camera", "medio"), alvo_x, altura, quadros, tomada.get("tremor", 0.0))

# Encenação própria do episódio (props, efeitos, câmera diferente...)
arquivo = AQUI / f"encenacao_{plano['id'].replace('-', '_')}.py"
if arquivo.exists():
    spec = importlib.util.spec_from_file_location("encenacao", arquivo)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    ctx = dict(cena=cena, colecao=col, tomada=tomada, plano=plano, canal=canal, bonecos=bonecos, camera=cam,
               quadros=quadros, fps=fps, kit=kit3d, raiz=RAIZ)
    if hasattr(mod, "todas"):
        mod.todas(ctx)
    if hasattr(mod, f"tomada_{tid}"):
        getattr(mod, f"tomada_{tid}")(ctx)

nome = f"tomada-{tid:02d}"
pasta_ep = RAIZ / "saida" / "ep" / plano["id"]
if previa:
    destino = pasta_ep / "previa"
    destino.mkdir(parents=True, exist_ok=True)
    for rotulo, q in (("a", 0), ("b", quadros // 2), ("c", quadros - 1)):
        cena.frame_set(q)
        cena.render.filepath = str(destino / f"t{tid:02d}-{rotulo}.png")
        bpy.ops.render.render(write_still=True)
    print("PREVIA_OK", destino)
else:
    quadros_dir = pasta_ep / nome
    if quadros_dir.exists():
        shutil.rmtree(quadros_dir)
    quadros_dir.mkdir(parents=True)
    # Os JPGs de cada quadro ficam: a montagem lê quadro a quadro (ler o MP4 perdia quadros).
    cena.render.image_settings.file_format = "JPEG"
    cena.render.image_settings.quality = 92
    cena.render.filepath = str(quadros_dir / "####")
    bpy.ops.render.render(animation=True)
    mp4 = pasta_ep / f"{nome}.mp4"  # só para assistir e revisar
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(fps), "-start_number", "0", "-i", str(quadros_dir / "%04d.jpg"),
                    "-vf", "scale=1080:1920:flags=lanczos", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", str(mp4)], check=True)
    print("TOMADA_OK", mp4)
