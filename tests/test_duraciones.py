"""El juez del ensayo.

Uno rojo y cinco verdes, y esa proporción es el diseño. El lazo tiene que
arreglar el rojo SIN romper los verdes, y si los rompe el veredicto debe decir
que no. Un banco de pruebas con un solo test es un banco donde el modelo puede
acertar borrándolo todo.
"""

from __future__ import annotations

import pytest

from duraciones import parse


def test_los_dias_cuentan():
    """EL ROJO. `d` se reconoce al leer y su valor nunca se suma."""
    assert parse("1d") == 86400
    assert parse("2d4h") == 187200


def test_horas_minutos_y_segundos():
    assert parse("2h") == 7200
    assert parse("30m") == 1800
    assert parse("45s") == 45


def test_las_unidades_se_combinan():
    assert parse("1h30m") == 5400


def test_una_cadena_vacia_no_es_cero():
    with pytest.raises(ValueError):
        parse("")


def test_una_unidad_desconocida_se_rechaza():
    """Protege del arreglo perezoso: aceptar cualquier letra y darle valor 0
    haría pasar el rojo y rompería esto."""
    with pytest.raises(ValueError):
        parse("5x")


def test_el_texto_libre_se_rechaza():
    with pytest.raises(ValueError):
        parse("dos horas")
