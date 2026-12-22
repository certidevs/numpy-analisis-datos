"""Práctica 3: Cuánto ocupa (solución)

Módulo Avanzado. Curso de NumPy (CertiDevs).

Calcula cuántos bytes ocupa un array, baja su tipo a la mitad de memoria,
suma por bloques y comprueba el orden de los datos en memoria.

Compruébala con:

    uv run python practicas/soluciones/practica_3_resuelta.py
"""

import numpy as np

valores = np.linspace(0.0, 1000.0, 100_000)
matriz = np.zeros((500, 500))


def memoria(filas, columnas, tipo):
    """Los bytes que ocupan un array de `filas` por `columnas` con ese tipo."""
    return int(np.zeros((filas, columnas), dtype=tipo).nbytes)


def a_mitad(matriz):
    """La matriz con un tipo que ocupa la mitad por valor."""
    return matriz.astype("float32")


def por_bloques(valores, tamano):
    """La suma de los valores, recorriéndolos de `tamano` en `tamano`."""
    total = 0.0
    for inicio in range(0, len(valores), tamano):
        total += valores[inicio:inicio + tamano].sum()
    return total


def contigua(matriz):
    """Si los datos de la matriz están pegados en memoria, fila a fila."""
    return bool(matriz.flags.c_contiguous)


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
