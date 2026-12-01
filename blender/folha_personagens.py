"""Folha de aprovação do elenco 3D: todos os personagens lado a lado, saida/folha-personagens-3d.png

Uso: blender -b -P blender/folha_personagens.py -- [canal.json]
"""

import json
import sys
from pathlib import Path

import bpy

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
sys.path.insert(0, str(AQUI))
import kit3d  # noqa: E402

args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
canal = json.loads((RAIZ / (args[0] if args else "canal.json")).read_text(encoding="utf-8"))
cena = kit3d.limpar_cena(largura=1920, altura=1080)
col = cena.collection
kit3d.cenario(cena, "liso", {"cenarios": {"liso": {"base": "liso", "cores": {"ceu": "#2b2d42", "ceu2": "#3a3d5c", "chao": "#22232f"}}}}, RAIZ, col)
elenco = list(canal["personagens"].items())
passo = 0.95
inicio = -passo * (len(elenco) - 1) / 2
for i, (chave, p) in enumerate(elenco):
    b = kit3d.Boneco(chave, p["visual"], col)
    kit3d.animar(b, 0, 0.6, "tchau" if i % 2 else "parado", "feliz", 0.0, inicio + i * passo)

dados = bpy.data.cameras.new("camera")
dados.lens = 50
cam = bpy.data.objects.new("camera", dados)
col.objects.link(cam)
cena.camera = cam
largura = max(2.4, passo * len(elenco) + 0.6)
from mathutils import Vector  # noqa: E402

cam.location = (0, -largura * 1.45, 1.0)
cam.rotation_euler = (Vector((0, 0, 0.72)) - cam.location).to_track_quat("-Z", "Y").to_euler()
cena.frame_set(0)
cena.render.filepath = str(RAIZ / "saida" / "folha-personagens-3d.png")
bpy.ops.render.render(write_still=True)
print("FOLHA_OK", cena.render.filepath)
