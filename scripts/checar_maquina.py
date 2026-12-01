"""Confere o que está instalado e diz se este computador aguenta 2D, 3D ou os dois.

Uso: python scripts/checar_maquina.py
"""

import sys as _sys
_sys.stdout.reconfigure(encoding="utf-8")
import importlib.util
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path


def rodar(cmd):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=20).stdout.strip()
    except Exception:
        return ""


def achar_blender():
    if shutil.which("blender"):
        return shutil.which("blender")
    candidatos = []
    if platform.system() == "Windows":
        base = Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Blender Foundation"
        candidatos = sorted(base.glob("Blender*/blender.exe"), reverse=True)
    elif platform.system() == "Darwin":
        candidatos = [Path("/Applications/Blender.app/Contents/MacOS/Blender")]
    for c in candidatos:
        if Path(c).exists():
            return str(c)
    return None


def main():
    ok = lambda b: "OK   " if b else "FALTA"
    linhas = []
    py_ok = sys.version_info >= (3, 10)
    linhas.append((py_ok, f"Python {platform.python_version()} (precisa 3.10+)"))
    for mod, pip in (("edge_tts", "edge-tts"), ("numpy", "numpy"), ("PIL", "pillow")):
        linhas.append((importlib.util.find_spec(mod) is not None, f"pacote Python {pip}  -> pip install -r requirements.txt"))
    linhas.append((bool(shutil.which("ffmpeg")), "ffmpeg (corta áudio, tira quadros para revisão)"))
    node = rodar(["node", "--version"])
    linhas.append((node.startswith("v") and int(node[1:].split(".")[0]) >= 18, f"Node.js {node or '-'} (precisa 18+)"))
    linhas.append(((Path(__file__).resolve().parent.parent / "node_modules").exists(), "dependências do Remotion -> npm install"))
    blender = achar_blender()
    versao_blender = rodar([blender, "--version"]).splitlines()[0] if blender else ""
    linhas.append((bool(blender), f"Blender {versao_blender or '-'} (só para o estilo 3D)"))
    gpu = rodar(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader"]) if shutil.which("nvidia-smi") else ""
    linhas.append((bool(gpu), f"placa NVIDIA: {gpu or 'não encontrada'}"))

    print("\n== Máquina ==")
    for b, texto in linhas:
        print(f"[{ok(b)}] {texto}")

    base_ok = all(b for b, _ in linhas[:7])
    print("\n== Recomendação ==")
    if not base_ok:
        print("Instale o que está FALTA nas primeiras linhas: sem isso nada roda (nem o 2D).")
    if gpu and blender:
        print("Dá para fazer 3D com folga. O 2D também roda, e é bem mais rápido.")
    elif blender:
        print("3D roda (EEVEE), mas sem placa NVIDIA o render fica lento: comece pelo 2D e teste 1 tomada 3D antes de decidir.")
    else:
        print("Faça 2D: roda em qualquer computador. Para 3D, instale o Blender (blender.org) e rode este teste de novo.")
    if platform.system() == "Windows" and shutil.which("powercfg"):
        print("Notebook: renderize ligado na tomada (na bateria o Windows derruba a placa de vídeo e o render trava).")


main()
