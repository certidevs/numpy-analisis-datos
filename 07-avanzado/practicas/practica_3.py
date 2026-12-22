"""Práctica 3: Cuánto ocupa

Módulo Avanzado. Curso de NumPy (CertiDevs).

Calcula cuántos bytes ocupa un array, baja su tipo a la mitad de memoria,
suma por bloques y comprueba el orden de los datos en memoria.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python practicas/practica_3.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_3_resuelta.py.
"""

import numpy as np

valores = np.linspace(0.0, 1000.0, 100_000)
matriz = np.zeros((500, 500))


def memoria(filas, columnas, tipo):
    """Los bytes que ocupan un array de `filas` por `columnas` con ese tipo."""
    raise NotImplementedError("Falta escribir la función memoria")


def a_mitad(matriz):
    """La matriz con un tipo que ocupa la mitad por valor."""
    raise NotImplementedError("Falta escribir la función a_mitad")


def por_bloques(valores, tamano):
    """La suma de los valores, recorriéndolos de `tamano` en `tamano`."""
    raise NotImplementedError("Falta escribir la función por_bloques")


def contigua(matriz):
    """Si los datos de la matriz están pegados en memoria, fila a fila."""
    raise NotImplementedError("Falta escribir la función contigua")

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

assert memoria(1000, 1000, "float64") == 8_000_000
assert memoria(1000, 1000, "float32") == 4_000_000
assert memoria(500, 500, "int64") == 2_000_000

mitad = a_mitad(matriz)
assert mitad.dtype == np.float32
assert mitad.nbytes == matriz.nbytes // 2
assert mitad.shape == matriz.shape

# la suma por bloques es la misma
assert round(float(por_bloques(valores, 1000)), 6) == round(float(valores.sum()), 6)
assert round(float(por_bloques(valores, 7)), 6) == round(float(valores.sum()), 6)

# el orden de memoria
assert contigua(matriz)
assert not contigua(matriz.T)

print("Práctica completa: todas las comprobaciones pasan.")
