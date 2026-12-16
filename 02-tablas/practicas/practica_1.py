"""Práctica 1: La tabla de 2024

Módulo Tablas de números. Curso NumPy para análisis de datos (CertiDevs).

Construye la tabla de importes por categoría y mes de 2024 (filas:
categorías alfabéticas; columnas: enero a diciembre) y resúmela con
operaciones por ejes. El orden de las categorías es el alfabético:
Acampada, Accesorios, Calzado, Electrónica, Mochilas, Ropa.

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


def tabla_2024(ventas):
    """La matriz 6 por 12 con los importes de 2024 por categoría y mes."""
    raise NotImplementedError


def peso_anual(matriz):
    """El peso de cada categoría sobre el total del año, con cuatro decimales."""
    raise NotImplementedError


def semestres(matriz):
    """Una tupla con la suma del primer y del segundo semestre por categoría."""
    raise NotImplementedError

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
