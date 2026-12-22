"""Práctica 2: Una recta por mínimos cuadrados (solución)

Módulo Álgebra lineal. Curso de NumPy (CertiDevs).

El catálogo dice cuánto cuesta cada producto y cuánto le cuesta a la tienda.
Ajusta una recta que prediga el coste a partir del precio y mide su error. No
hay solución exacta: hay mínimos cuadrados.

Compruébala con:

    uv run python practicas/soluciones/practica_2_resuelta.py
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

catalogo = pd.read_csv(DATOS / "productos.csv")
precios = catalogo["precio"].to_numpy()
costes = catalogo["coste"].to_numpy()


def matriz_diseno(precios):
    """La matriz con una columna de unos y otra con los precios."""
    return np.column_stack([np.ones(len(precios)), precios])


def ajustar(matriz, objetivos):
    """Una tupla con la ordenada en el origen y la pendiente, con cuatro decimales."""
    solucion, *_ = np.linalg.lstsq(matriz, objetivos, rcond=None)
    return tuple(round(float(v), 4) for v in solucion)


def predecir(coeficientes, matriz):
    """El coste previsto de cada producto, con dos decimales."""
    return np.round(matriz @ np.array(coeficientes), 2)


def error_medio(coeficientes, matriz, objetivos):
    """El error medio al cuadrado de la recta, con cuatro decimales."""
    predicho = matriz @ np.array(coeficientes)
    return round(float(np.mean((predicho - objetivos) ** 2)), 4)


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
