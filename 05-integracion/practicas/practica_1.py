"""Práctica 1: De array a DataFrame y vuelta

Módulo Integración con pandas y Matplotlib. Curso de NumPy (CertiDevs).

Pasa dos columnas de la tabla de ventas a pandas, ponles nombre, comprueba que
los datos son los mismos y vuelve a NumPy.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python practicas/practica_1.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv")
importes = ventas["importe"].to_numpy()
unidades = ventas["unidades"].to_numpy()


def a_columna(valores, nombre):
    """Los valores como una columna de pandas con ese nombre."""
    raise NotImplementedError("Falta escribir la función a_columna")


def a_tabla(valores, unidades):
    """Una tabla de pandas con dos columnas: importe y unidades."""
    raise NotImplementedError("Falta escribir la función a_tabla")


def de_vuelta(tabla):
    """La tabla como array de dos columnas, en el mismo orden."""
    raise NotImplementedError("Falta escribir la función de_vuelta")


def son_los_mismos(tabla, valores):
    """Si la columna importe de la tabla coincide con `valores`."""
    raise NotImplementedError("Falta escribir la función son_los_mismos")

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

columna = a_columna(importes, "importe")
assert isinstance(columna, pd.Series)
assert columna.name == "importe"
assert len(columna) == len(importes)
assert np.allclose(columna.to_numpy(), importes)

tabla = a_tabla(importes, unidades)
assert isinstance(tabla, pd.DataFrame)
assert tabla.columns.tolist() == ["importe", "unidades"]
assert tabla.shape == (12638, 2)

# la vuelta a NumPy no pierde valores ni orden
matriz = de_vuelta(tabla)
assert matriz.shape == (12638, 2)
assert np.array_equal(matriz[:, 0], importes)

assert son_los_mismos(tabla, importes)
assert not son_los_mismos(tabla, unidades)

print("Práctica completa: todas las comprobaciones pasan.")
