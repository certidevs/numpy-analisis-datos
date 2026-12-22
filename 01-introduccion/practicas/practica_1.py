"""Práctica 1: Tu primer array

Módulo Introducción e instalación. Curso de NumPy (CertiDevs).

Convierte una lista de precios en un array, mídelo (ejes, valores y memoria) y
aplica una operación a todos los precios a la vez, sin bucles. No hace falta
ningún dato del curso: los precios están escritos aquí.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python practicas/practica_1.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_1_resuelta.py.
"""

import numpy as np

precios = [46.5, 13.5, 69.0, 299.0, 22.5, 164.5]


def crear(precios):
    """La lista de precios como array de NumPy."""
    raise NotImplementedError("Falta escribir la función crear")


def con_descuento(precios, porcentaje):
    """Todos los precios rebajados un `porcentaje`, en una sola operación."""
    raise NotImplementedError("Falta escribir la función con_descuento")


def descripcion(array):
    """Una tupla con el número de ejes, el número de valores y los bytes."""
    raise NotImplementedError("Falta escribir la función descripcion")

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

array = crear(precios)
assert array.shape == (6,)
assert array.dtype == np.float64

# la operación afecta a todos los valores
assert np.allclose(con_descuento(precios, 0.10), [41.85, 12.15, 62.1, 269.1, 20.25, 148.05])
assert round(float(crear(precios).sum()), 2) == 615.0

# lo que ocupa y cuántos valores hay
assert descripcion(array) == (1, 6, 48)
assert descripcion(np.array([[1, 2, 3], [4, 5, 6]])) == (2, 6, 48)

assert round(float(con_descuento(precios, 0.0).sum()), 2) == 615.0

print("Práctica completa: todas las comprobaciones pasan.")
