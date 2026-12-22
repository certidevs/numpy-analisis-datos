"""Práctica 1: De array a DataFrame y vuelta (solución)

Módulo Integración con pandas y Matplotlib. Curso de NumPy (CertiDevs).

Pasa dos columnas de la tabla de ventas a pandas, ponles nombre, comprueba que
los datos son los mismos y vuelve a NumPy.

Compruébala con:

    uv run python practicas/soluciones/practica_1_resuelta.py
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv")
importes = ventas["importe"].to_numpy()
unidades = ventas["unidades"].to_numpy()


def a_columna(valores, nombre):
    """Los valores como una columna de pandas con ese nombre."""
    return pd.Series(valores, name=nombre)


def a_tabla(valores, unidades):
    """Una tabla de pandas con dos columnas: importe y unidades."""
    return pd.DataFrame({"importe": valores, "unidades": unidades})


def de_vuelta(tabla):
    """La tabla como array de dos columnas, en el mismo orden."""
    return tabla.to_numpy()


def son_los_mismos(tabla, valores):
    """Si la columna importe de la tabla coincide con `valores`."""
    return bool(np.array_equal(tabla["importe"].to_numpy(), valores))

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
