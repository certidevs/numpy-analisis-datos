"""Práctica 2: Elegir con una condición

Módulo Introducción e instalación. Curso de NumPy (CertiDevs).

Con un array de notas, decide cuántas son aprobadas, devuelve las que lo son y
saca la media. La comparación es una operación más sobre el array: no hay bucle
y no hay `if` por valor.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python practicas/practica_2.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_2_resuelta.py.
"""

import numpy as np

notas = np.array([4.5, 7.2, 8.9, 3.1, 6.0])


def aprobadas(valores, nota_minima):
    """Cuántas notas son mayores o iguales que `nota_minima`."""
    raise NotImplementedError("Falta escribir la función aprobadas")


def notas_aprobadas(valores, nota_minima):
    """Las notas aprobadas, en el mismo orden que entraron."""
    raise NotImplementedError("Falta escribir la función notas_aprobadas")


def media(valores):
    """La media del array, como float."""
    raise NotImplementedError("Falta escribir la función media")

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

assert aprobadas(notas, 5.0) == 3
assert aprobadas(notas, 7.0) == 2

assert np.allclose(notas_aprobadas(notas, 5.0), [7.2, 8.9, 6.0])
assert len(notas_aprobadas(notas, 5.0)) == aprobadas(notas, 5.0)

assert media(notas) == 5.94
assert media(np.array([2.0, 4.0])) == 3.0

assert aprobadas(notas, 0.0) == len(notas), "con el listón a cero todas son aprobadas"

print("Práctica completa: todas las comprobaciones pasan.")
