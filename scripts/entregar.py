"""Monta a pasta de postagem: postar/epN/ com o vídeo, as 2 thumbs e o texto.txt.

Uso: python scripts/entregar.py public/ep/<id>/plano.json [epN]
Sem o nome da pasta, usa o próximo número livre (ep1, ep2...).
"""

import sys as _sys
_sys.stdout.reconfigure(encoding="utf-8")
import json
import re
import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def proxima_pasta(postar: Path):
    usados = [int(m.group(1)) for p in postar.glob("ep*") if (m := re.fullmatch(r"ep(\d+)", p.name))]
    return f"ep{max(usados, default=0) + 1}"


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    plano = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    ep_id = plano["id"]
    postar = RAIZ / "postar"
    postar.mkdir(exist_ok=True)
    destino = postar / (sys.argv[2] if len(sys.argv) > 2 else proxima_pasta(postar))
    destino.mkdir(exist_ok=True)

    arquivos = {
        RAIZ / "saida" / f"{ep_id}.mp4": destino / f"{ep_id}.mp4",
        RAIZ / "saida" / f"{ep_id}-thumb-vertical.png": destino / "thumb-vertical.png",
        RAIZ / "saida" / f"{ep_id}-thumb-horizontal.jpg": destino / "thumb-horizontal.jpg",
    }
    faltando = [str(a.relative_to(RAIZ)) for a in arquivos if not a.exists()]
    if faltando:
        sys.exit("Falta gerar: " + ", ".join(faltando))
    for origem, alvo in arquivos.items():
        shutil.copy2(origem, alvo)

    hashtags = " ".join(h if h.startswith("#") else f"#{h}" for h in plano.get("hashtags", []))
    texto = (
        f"Postar em: {plano.get('postar_em', '(escolha o dia)')}\n\n"
        f"TÍTULO\n{plano['titulo']}\n\n"
        f"DESCRIÇÃO\n{plano.get('descricao', '')}\n\n"
        f"HASHTAGS\n{hashtags}\n"
    )
    (destino / "texto.txt").write_text(texto, encoding="utf-8")
    print(f"ENTREGA_OK {destino}")


main()
