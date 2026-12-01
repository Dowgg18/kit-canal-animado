"""Renderiza as tomadas 3D de um episódio no Blender, uma por vez.

Uso:
  python scripts/renderizar_3d.py public/ep/<id>/plano.json            todas que ainda não existem
  python scripts/renderizar_3d.py public/ep/<id>/plano.json 3,7        só essas (refaz mesmo se existir)
  python scripts/renderizar_3d.py public/ep/<id>/plano.json --previa   3 quadros por tomada, rápido
  --rascunho  meia resolução (para testar ritmo antes do render final)

Pula as tomadas que já têm saida/ep/<id>/tomada-NN.mp4: dá para parar e continuar depois.
Um Blender por vez: dois ao mesmo tempo estouram a memória da placa.
"""

import sys as _sys
_sys.stdout.reconfigure(encoding="utf-8")
import json
import os
import platform
import shutil
import subprocess
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def achar_blender():
    if os.environ.get("BLENDER"):
        return os.environ["BLENDER"]
    if shutil.which("blender"):
        return shutil.which("blender")
    if platform.system() == "Windows":
        base = Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Blender Foundation"
        achados = sorted(base.glob("Blender*/blender.exe"), reverse=True)
        if achados:
            return str(achados[0])
    mac = Path("/Applications/Blender.app/Contents/MacOS/Blender")
    if mac.exists():
        return str(mac)
    sys.exit("Não achei o Blender. Instale em blender.org ou defina a variável BLENDER com o caminho do executável.")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    arquivo = Path(sys.argv[1])
    plano = json.loads(arquivo.read_text(encoding="utf-8"))
    extras = [a for a in sys.argv[2:] if a.startswith("--")]
    lista = next((a for a in sys.argv[2:] if not a.startswith("--")), None)
    escolhidas = {int(x) for x in lista.split(",")} if lista else None
    blender = achar_blender()
    pasta = RAIZ / "saida" / "ep" / plano["id"]
    pasta.mkdir(parents=True, exist_ok=True)
    log = pasta / "render.log"
    for t in plano["tomadas"]:
        tid = t["id"]
        if escolhidas and tid not in escolhidas:
            continue
        mp4 = pasta / f"tomada-{tid:02d}.mp4"
        if not escolhidas and "--previa" not in extras and mp4.exists():
            print(f"tomada {tid:2d}: já existe, pulando")
            continue
        ini = time.time()
        cmd = [blender, "-b", "--factory-startup", "-P", str(RAIZ / "blender" / "renderizar_tomada.py"), "--", str(arquivo), str(tid), *extras]
        with log.open("a", encoding="utf-8") as f:
            r = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT)
        estado = "OK" if r.returncode == 0 else f"FALHOU (veja {log.relative_to(RAIZ)})"
        print(f"tomada {tid:2d}: {time.time() - ini:5.0f}s  {estado}")
        if r.returncode != 0:
            sys.exit(1)
    print("RENDER_OK")


main()
