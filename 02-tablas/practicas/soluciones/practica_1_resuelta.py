"""Práctica 1: La tabla de 2024 (solución)

Módulo Tablas de números. Curso NumPy para análisis de datos (CertiDevs).

Construye la tabla de importes por categoría y mes de 2024 (filas:
categorías alfabéticas; columnas: enero a diciembre) y resúmela con
operaciones por ejes. El orden de las categorías es el alfabético:
Acampada, Accesorios, Calzado, Electrónica, Mochilas, Ropa.

Compruébala con:

    uv run python practicas/soluciones/practica_1_resuelta.py
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv")


def tabla_2024(ventas):
    """La matriz 6 por 12 con los importes de 2024 por categoría y mes."""
    ventas_2024 = ventas[ventas["fecha"].str.startswith("2024")]
    mes = pd.to_datetime(ventas_2024["fecha"]).dt.month
    tabla = ventas_2024.groupby(["categoria", mes])["importe"].sum().unstack()
    return tabla.sort_index().to_numpy()


def peso_anual(matriz):
    """El peso de cada categoría sobre el total del año, con cuatro decimales."""
    totales = matriz.sum(axis=1)
    return np.round(totales / totales.sum(), 4)


def semestres(matriz):
    """Una tupla con la suma del primer y del segundo semestre por categoría."""
    primero = matriz[:, :6].sum(axis=1)
    segundo = matriz[:, 6:].sum(axis=1)
    return (np.round(primero, 2), np.round(segundo, 2))

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# forma de la tabla
assert tabla_2024(ventas).shape == (6, 12)

# total de 2024
assert round(float(round(float(tabla_2024(ventas).sum()), 2)), 6) == 398287.56

# suma de los pesos
assert round(float(peso_anual(tabla_2024(ventas)).sum()), 6) == 1.0001

# primer semestre por categoría
assert np.allclose(semestres(tabla_2024(ventas))[0], np.array([31165.72, 31333.98, 27036.7 , 21955.14, 30761.04, 52084.25]))

# segundo semestre por categoría
assert np.allclose(semestres(tabla_2024(ventas))[1], np.array([26207.64, 32540.24, 24080.27, 33436.28, 29805.09, 57881.21]))

assert abs(peso_anual(tabla_2024(ventas)).sum() - 1.0) < 1e-3, "los pesos deben sumar 1"

print("Práctica completa: todas las comprobaciones pasan.")
