"""Cria os efeitos sonoros básicos em public/sons/ (sintetizados aqui, sem direito autoral de ninguém).

Uso: python scripts/sons.py
Para um som novo, escreva uma função que devolve as amostras e ponha no dicionário SONS.
Também dá para colocar qualquer .wav seu em public/sons/ e usar pelo nome no roteiro.
"""

import sys as _sys
_sys.stdout.reconfigure(encoding="utf-8")
import wave
from pathlib import Path

import numpy as np

TAXA = 44100
PASTA = Path(__file__).resolve().parent.parent / "public" / "sons"
rng = np.random.default_rng(7)


def t(seg):
    return np.linspace(0, seg, int(TAXA * seg), endpoint=False)


def envelope(n, ataque=0.01, queda=4.0):
    x = np.linspace(0, 1, n)
    return np.minimum(1, x / max(ataque, 1e-4)) * np.exp(-queda * x)


def ruido_filtrado(seg, corte_ini, corte_fim):
    """Ruído passando por um passa-baixa que varre de corte_ini a corte_fim (Hz)."""
    n = int(TAXA * seg)
    r = rng.standard_normal(n)
    cortes = np.linspace(corte_ini, corte_fim, n)
    saida = np.zeros(n)
    y = 0.0
    for i in range(n):
        a = 1 - np.exp(-2 * np.pi * cortes[i] / TAXA)
        y += a * (r[i] - y)
        saida[i] = y
    return saida / (np.abs(saida).max() + 1e-9)


def whoosh():
    s = ruido_filtrado(0.45, 300, 4000) * np.sin(np.linspace(0, np.pi, int(TAXA * 0.45))) ** 2
    return s * 0.8


def pop():
    x = t(0.12)
    return np.sin(2 * np.pi * (900 - 5000 * x) * x) * envelope(len(x), 0.002, 30)


def boom():
    x = t(1.2)
    grave = np.sin(2 * np.pi * (70 - 30 * x) * x) * envelope(len(x), 0.005, 4)
    return grave * 0.9 + ruido_filtrado(1.2, 900, 80) * envelope(len(x), 0.002, 6) * 0.6


def ding():
    x = t(1.0)
    return (np.sin(2 * np.pi * 1320 * x) + 0.5 * np.sin(2 * np.pi * 2640 * x)) * envelope(len(x), 0.003, 5) * 0.6


def boing():
    x = t(0.6)
    freq = 220 + 180 * np.sin(2 * np.pi * 9 * x) * np.exp(-4 * x)
    return np.sin(2 * np.pi * np.cumsum(freq) / TAXA) * envelope(len(x), 0.005, 4)


def erro():
    x = t(0.5)
    return np.sign(np.sin(2 * np.pi * 140 * x)) * 0.35 * envelope(len(x), 0.005, 2)


def tic():
    x = t(0.05)
    return rng.standard_normal(len(x)) * envelope(len(x), 0.001, 60) * 0.6


def sucesso():
    notas = [523, 659, 784, 1047]
    partes = []
    for i, f in enumerate(notas):
        x = t(0.14 if i < 3 else 0.5)
        partes.append(np.sin(2 * np.pi * f * x) * envelope(len(x), 0.004, 3 if i == 3 else 8) * 0.5)
    return np.concatenate(partes)


def suspense():
    x = t(2.5)
    return (np.sin(2 * np.pi * 55 * x) + 0.4 * np.sin(2 * np.pi * 58.3 * x)) * np.minimum(1, x / 0.8) * np.exp(-0.6 * x) * 0.7


def tremor():
    x = t(1.6)
    return ruido_filtrado(1.6, 120, 60) * (0.6 + 0.4 * np.sin(2 * np.pi * 11 * x)) * envelope(len(x), 0.05, 1.5)


def risadinha():
    partes = []
    for i in range(5):
        x = t(0.09)
        partes.append(np.sin(2 * np.pi * (620 - i * 30) * x) * envelope(len(x), 0.005, 6) * 0.4)
        partes.append(np.zeros(int(TAXA * 0.05)))
    return np.concatenate(partes)


SONS = {f.__name__: f for f in (whoosh, pop, boom, ding, boing, erro, tic, sucesso, suspense, tremor, risadinha)}


def salvar(nome, amostras):
    a = np.clip(amostras / (np.abs(amostras).max() + 1e-9) * 0.85, -1, 1)
    with wave.open(str(PASTA / f"{nome}.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(TAXA)
        w.writeframes((a * 32767).astype(np.int16).tobytes())


if __name__ == "__main__":
    PASTA.mkdir(parents=True, exist_ok=True)
    for nome, f in SONS.items():
        if not (PASTA / f"{nome}.wav").exists():
            salvar(nome, f())
    print("sons prontos:", ", ".join(SONS))
