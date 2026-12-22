"""Práctica 1: Resolver el sistema (solución)

Módulo Álgebra lineal. Curso de NumPy (CertiDevs).

Tres combinaciones de productos dan un sistema de tres ecuaciones con tres
incógnitas. Resuélvelo, comprueba que la matriz tiene inversa y mide cuánto se
desvía la solución de las ecuaciones.

Compruébala con:

    uv run python practicas/soluciones/practica_1_resuelta.py
"""

import numpy as np

compras = np.array([[2.0, 1.0, 0.0], [1.0, 3.0, 1.0], [0.0, 1.0, 2.0]])
total = np.array([5.0, 10.0, 6.0])


def resolver(matriz, totales):
    """El vector `x` que cumple `matriz @ x = totales`."""
    return np.linalg.solve(matriz, totales)


def determinante(matriz):
    """El determinante de la matriz, con seis decimales."""
    return round(float(np.linalg.det(matriz)), 6)


def residuo(matriz, totales, solucion):
    """La mayor diferencia entre el lado izquierdo y el derecho, con seis decimales."""
    return round(float(np.abs(matriz @ solucion - totales).max()), 6)


def tiene_inversa(matriz):
    """Si la matriz se puede invertir."""
    return bool(abs(np.linalg.det(matriz)) > 1e-9)


# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

solucion = resolver(compras, total)
assert np.allclose(solucion, [1.375, 2.25, 1.875])
assert solucion.shape == (3,)

# la matriz se puede invertir
assert determinante(compras) == 8.0
assert tiene_inversa(compras)

# la solución cumple las tres ecuaciones
assert residuo(compras, total, solucion) == 0.0
assert np.allclose(compras @ solucion, total)

# una matriz singular no tiene inversa
singular = np.array([[1.0, 2.0], [2.0, 4.0]])
assert determinante(singular) == 0.0
assert not tiene_inversa(singular)

print("Práctica completa: todas las comprobaciones pasan.")
