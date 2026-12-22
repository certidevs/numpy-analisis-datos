"""Práctica 3: El resumen de una columna

Módulo Estadística y números aleatorios. Curso de NumPy (CertiDevs).

Antes de dibujar nada se mide: media, mediana y desviación típica del importe,
el rango intercuartílico, dos percentiles y la correlación entre el importe y
las unidades vendidas.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python practicas/practica_3.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_3_resuelta.py.
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv")
catalogo = pd.read_csv(DATOS / "productos.csv")
importes = ventas["importe"].to_numpy()
unidades = ventas["unidades"].to_numpy()


def resumen(valores):
    """Una tupla con la media, la mediana y la desviación típica, con dos decimales."""
    raise NotImplementedError("Falta escribir la función resumen")


def rango_intercuartil(valores):
    """La distancia entre el percentil 75 y el 25, con dos decimales."""
    raise NotImplementedError("Falta escribir la función rango_intercuartil")


def percentil(valores, corte):
    """El valor por debajo del cual cae el `corte` por ciento de los datos."""
    raise NotImplementedError("Falta escribir la función percentil")


def correlacion(x, y):
    """La correlación entre dos columnas, con cuatro decimales."""
    raise NotImplementedError("Falta escribir la función correlacion")

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# las tres medidas de la columna de importes
assert resumen(importes) == (68.58, 44.96, 63.45)
assert resumen(importes)[1] < resumen(importes)[0], "hay importes grandes que suben la media"

# la mitad central de los datos
assert rango_intercuartil(importes) == 65.49

# dos cortes
assert percentil(importes, 90) == 164.5
assert percentil(importes, 10) == 14.9

# relación entre columnas
assert correlacion(importes, unidades) == -0.0207
assert correlacion(catalogo["precio"].to_numpy(), catalogo["coste"].to_numpy()) == 0.9664

assert abs(rango_intercuartil(importes) - (np.percentile(importes, 75) - np.percentile(importes, 25))) < 1e-9

print("Práctica completa: todas las comprobaciones pasan.")
