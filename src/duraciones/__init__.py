"""Convierte «2h30m» en segundos.

EL FALLO ESTÁ AQUÍ Y ES A PROPÓSITO: la unidad de días se acepta al leer y
nunca se suma, así que `parse("1d")` devuelve 0 en vez de 86400.

Está elegido con cuidado para que el ensayo mida lo que queremos medir:

  · **Un solo fichero.** El lazo recibe la ruta por `FILE=` y devuelve ese
    fichero entero; un fallo repartido probaría otra cosa.
  · **Un test rojo que ya existe.** Las tres condiciones del veredicto exigen
    que fallara ANTES. Una funcionalidad nueva no sirve de ensayo.
  · **El arreglo es una línea**, así que un diff largo significa que el modelo
    se puso a reescribir, y eso también es información.
  · **Hay tests verdes alrededor.** Si el modelo rompe uno para arreglar el
    otro, el veredicto tiene que decir que no. Un banco de pruebas donde sólo
    se puede acertar no prueba nada.
"""

from __future__ import annotations

import re

_TOKEN = re.compile(r"(\d+)([dhms])")

# La tabla de unidades. Falta `d`, y ese es el fallo entero: el token SÍ se
# reconoce arriba —por eso una entrada mal formada se sigue detectando— pero al
# no estar aquí su valor nunca se suma.
_SEGUNDOS = {"h": 3600, "m": 60, "s": 1}


def parse(texto: str) -> int:
    """Segundos totales de una duración como «1d2h30m».

    Lanza `ValueError` si la cadena no está formada sólo por pares número+unidad.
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
