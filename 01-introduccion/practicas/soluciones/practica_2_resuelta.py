"""Práctica 2: Elegir con una condición (solución)

Módulo Introducción e instalación. Curso de NumPy (CertiDevs).

Con un array de notas, decide cuántas son aprobadas, devuelve las que lo son y
saca la media. La comparación es una operación más sobre el array: no hay bucle
y no hay `if` por valor.

Compruébala con:

    uv run python practicas/soluciones/practica_2_resuelta.py
"""

import numpy as np

notas = np.array([4.5, 7.2, 8.9, 3.1, 6.0])


def aprobadas(valores, nota_minima):
    """Cuántas notas son mayores o iguales que `nota_minima`."""
    return int((valores >= nota_minima).sum())


def notas_aprobadas(valores, nota_minima):
    """Las notas aprobadas, en el mismo orden que entraron."""
    return valores[valores >= nota_minima]


def media(valores):
    """La media del array, como float."""
    return round(float(valores.mean()), 2)

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

assert aprobadas(notas, 5.0) == 3
assert aprobadas(notas, 7.0) == 2

assert np.allclose(notas_aprobadas(notas, 5.0), [7.2, 8.9, 6.0])
assert len(notas_aprobadas(notas, 5.0)) == aprobadas(notas, 5.0)

assert media(notas) == 5.94
assert media(np.array([2.0, 4.0])) == 3.0

assert aprobadas(notas, 0.0) == len(notas), "con el listón a cero todas son aprobadas"

print("Práctica completa: todas las comprobaciones pasan.")
