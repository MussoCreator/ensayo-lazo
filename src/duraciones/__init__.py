"""Convierte una duración escrita —«2h30m»— en segundos."""

from __future__ import annotations

import re

_TOKEN = re.compile(r"(\d+)([dhms])")

_SEGUNDOS = {"h": 3600, "m": 60, "s": 1}


def parse(texto: str) -> int:
    """Segundos totales de una duración como «1d2h30m».

    Unidades admitidas: `d` días, `h` horas, `m` minutos, `s` segundos.
    Lanza `ValueError` si la cadena no está formada sólo por pares
    número+unidad.
    """
    if not texto or not texto.strip():
        raise ValueError("duración vacía")

    limpio = texto.strip().lower()
    if not re.fullmatch(r"(\d+[dhms])+", limpio):
        raise ValueError(f"no es una duración: {texto!r}")

    total = 0
    for cantidad, unidad in _TOKEN.findall(limpio):
        total += int(cantidad) * _SEGUNDOS.get(unidad, 0)
    return total
