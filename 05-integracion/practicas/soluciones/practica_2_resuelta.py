"""Práctica 2: Los números del gráfico (solución)

Módulo Integración con pandas y Matplotlib. Curso de NumPy (CertiDevs).

Antes de dibujar las barras, prepara sus datos: el importe total de cada
categoría, la versión en miles para el eje y y el peso de cada una sobre el
total. Aquí no se dibuja nada: se comprueban los números que va a llevar la
figura del cuaderno.

Compruébala con:

    uv run python practicas/soluciones/practica_2_resuelta.py
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv")
categorias = sorted(ventas["categoria"].unique())
importes = ventas["importe"].to_numpy()


def total_por_categoria(categorias):
    """Un valor por categoría, en el orden de `categorias`."""
    filas = ventas["categoria"].to_numpy()
    return np.array([importes[filas == categoria].sum() for categoria in categorias])


def en_miles(valores):
    """Los mismos importes en miles, con un decimal."""
    return np.round(valores / 1000, 1)


def peso(valores):
    """La parte de cada categoría sobre el total, con cuatro decimales."""
    return np.round(valores / valores.sum(), 4)


def la_mayor(valores):
    """La posición de la categoría con más importe."""
    return int(np.argmax(valores))


# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

totales = total_por_categoria(categorias)
assert totales.shape == (6,)
assert np.allclose(np.round(totales, 2),
                   [121854.21, 140158.84, 106890.22, 123661.76, 132926.12, 241197.32])

# el eje y en miles
assert np.allclose(en_miles(totales)[:3], [121.9, 140.2, 106.9])

# la barra más alta y su peso
assert la_mayor(totales) == 5
assert categorias[la_mayor(totales)] == "Ropa"
assert np.allclose(peso(totales)[5], 0.2783, atol=1e-4)
assert np.allclose(peso(totales).sum(), 1.0, atol=1e-3)

assert la_mayor(en_miles(totales)) == la_mayor(totales), "cambiar la escala no cambia el orden"

print("Práctica completa: todas las comprobaciones pasan.")
