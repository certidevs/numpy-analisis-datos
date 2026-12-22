"""Práctica 2: El descuento de cada categoría

Módulo Operaciones y broadcasting. Curso de NumPy (CertiDevs).

Con la tabla de importes por categoría y mes de 2024, reparte el peso de cada
categoría en cada mes, aplica a cada fila su propio descuento y cuenta las
casillas que superan la media. `descuentos` llega con forma `(6, 1)`: una
columna que hay que alinear con las filas de la tabla.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python practicas/practica_2.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv")
ventas_2024 = ventas[ventas["fecha"].str.startswith("2024")]
mes = pd.to_datetime(ventas_2024["fecha"]).dt.month
tabla = ventas_2024.groupby(["categoria", mes])["importe"].sum().unstack()
matriz = tabla.sort_index().to_numpy()
descuentos = np.array([[0.05], [0.10], [0.02], [0.08], [0.03], [0.06]])


def peso_de_mes(matriz):
    """El peso de cada categoría en cada mes, con cuatro decimales."""
    raise NotImplementedError("Falta escribir la función peso_de_mes")


def con_descuento(matriz, descuentos):
    """La tabla aplicando a cada fila el descuento de su categoría, con dos decimales."""
    raise NotImplementedError("Falta escribir la función con_descuento")


def por_encima(matriz):
    """Cuántas casillas superan la media de toda la tabla y qué importes suman."""
    raise NotImplementedError("Falta escribir la función por_encima")

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# el peso de cada mes suma 1
peso = peso_de_mes(matriz)
assert peso.shape == (6, 12)
assert np.allclose(peso.sum(axis=0), np.ones(12), atol=1e-3), "cada mes debe repartir el 100 %"
assert np.allclose(peso[:2, 0], np.array([0.0435, 0.1335]))

# el descuento baja el total y no cambia la forma
bajado = con_descuento(matriz, descuentos)
assert bajado.shape == matriz.shape
assert np.allclose(bajado[0, :4], np.array([1167.46, 591.49, 2428.78, 5614.74]))
assert round(float(bajado.sum()), 2) == 375162.91

# las casillas por encima de la media
assert por_encima(matriz) == (29, 241609.91)

assert bajado.sum() <= matriz.sum(), "un descuento no puede subir el total"

print("Práctica completa: todas las comprobaciones pasan.")
