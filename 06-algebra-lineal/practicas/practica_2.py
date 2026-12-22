"""Práctica 2: Una recta por mínimos cuadrados

Módulo Álgebra lineal. Curso de NumPy (CertiDevs).

El catálogo dice cuánto cuesta cada producto y cuánto le cuesta a la tienda.
Ajusta una recta que prediga el coste a partir del precio y mide su error. No
hay solución exacta: hay mínimos cuadrados.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python practicas/practica_2.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

catalogo = pd.read_csv(DATOS / "productos.csv")
precios = catalogo["precio"].to_numpy()
costes = catalogo["coste"].to_numpy()


def matriz_diseno(precios):
    """La matriz con una columna de unos y otra con los precios."""
    raise NotImplementedError("Falta escribir la función matriz_diseno")


def ajustar(matriz, objetivos):
    """Una tupla con la ordenada en el origen y la pendiente, con cuatro decimales."""
    raise NotImplementedError("Falta escribir la función ajustar")


def predecir(coeficientes, matriz):
    """El coste previsto de cada producto, con dos decimales."""
    raise NotImplementedError("Falta escribir la función predecir")


def error_medio(coeficientes, matriz, objetivos):
    """El error medio al cuadrado de la recta, con cuatro decimales."""
    raise NotImplementedError("Falta escribir la función error_medio")

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

diseno = matriz_diseno(precios)
assert diseno.shape == (36, 2)
assert np.array_equal(diseno[:, 0], np.ones(36))
assert np.array_equal(diseno[:, 1], precios)

coeficientes = ajustar(diseno, costes)
assert coeficientes == (-9.6586, 0.6933)

predicho = predecir(coeficientes, diseno)
assert predicho.shape == (36,)
assert np.allclose(predicho[:3], [80.4, 104.39, 52.7])

# la recta mejora a la media
assert error_medio(coeficientes, diseno, costes) == 214.0397
assert error_medio(coeficientes, diseno, costes) < round(float(((costes - costes.mean()) ** 2).mean()), 4)

print("Práctica completa: todas las comprobaciones pasan.")
