"""Práctica 1: Resolver el sistema

Módulo Álgebra lineal. Curso de NumPy (CertiDevs).

Tres combinaciones de productos dan un sistema de tres ecuaciones con tres
incógnitas. Resuélvelo, comprueba que la matriz tiene inversa y mide cuánto se
desvía la solución de las ecuaciones.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python practicas/practica_1.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_1_resuelta.py.
"""

import numpy as np

compras = np.array([[2.0, 1.0, 0.0], [1.0, 3.0, 1.0], [0.0, 1.0, 2.0]])
total = np.array([5.0, 10.0, 6.0])


def resolver(matriz, totales):
    """El vector `x` que cumple `matriz @ x = totales`."""
    raise NotImplementedError("Falta escribir la función resolver")


def determinante(matriz):
    """El determinante de la matriz, con seis decimales."""
    raise NotImplementedError("Falta escribir la función determinante")


def residuo(matriz, totales, solucion):
    """La mayor diferencia entre el lado izquierdo y el derecho, con seis decimales."""
    raise NotImplementedError("Falta escribir la función residuo")


def tiene_inversa(matriz):
    """Si la matriz se puede invertir."""
    raise NotImplementedError("Falta escribir la función tiene_inversa")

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
