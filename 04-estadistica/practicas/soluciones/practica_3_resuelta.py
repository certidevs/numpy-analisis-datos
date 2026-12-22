"""Práctica 3: El resumen de una columna (solución)

Módulo Estadística y números aleatorios. Curso de NumPy (CertiDevs).

Antes de dibujar nada se mide: media, mediana y desviación típica del importe,
el rango intercuartílico, dos percentiles y la correlación entre el importe y
las unidades vendidas.

Compruébala con:

    uv run python practicas/soluciones/practica_3_resuelta.py
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv")
catalogo = pd.read_csv(DATOS / "productos.csv")
importes = ventas["importe"].to_numpy()
unidades = ventas["unidades"].to_numpy()


def resumen(valores):
    """Una tupla con la media, la mediana y la desviación típica, con dos decimales."""
    return (round(float(valores.mean()), 2), round(float(np.median(valores)), 2),
            round(float(valores.std()), 2))


def rango_intercuartil(valores):
    """La distancia entre el percentil 75 y el 25, con dos decimales."""
    primero, tercero = np.percentile(valores, [25, 75])
    return round(float(tercero - primero), 2)


def percentil(valores, corte):
    """El valor por debajo del cual cae el `corte` por ciento de los datos."""
    return round(float(np.percentile(valores, corte)), 2)


def correlacion(x, y):
    """La correlación entre dos columnas, con cuatro decimales."""
    return round(float(np.corrcoef(x, y)[0, 1]), 4)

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
