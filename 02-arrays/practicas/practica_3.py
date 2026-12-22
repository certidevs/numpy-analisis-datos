"""Práctica 3: Forma, copias y vistas

Módulo Arrays. Curso de NumPy (CertiDevs).

Trabajas con los doce primeros importes de `datos/ventas.csv`, pasados a una
matriz de 3 por 4. Las funciones cambian la forma del array y deciden cuándo
los datos se comparten con el original y cuándo se copian.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python practicas/practica_3.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_3_resuelta.py.
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

importes = pd.read_csv(DATOS / "ventas.csv")["importe"].to_numpy()
matriz = importes[:12].reshape(3, 4)


def plana(matriz):
    """La matriz como un solo array de una dimensión."""
    raise NotImplementedError("Falta escribir la función plana")


def girada(matriz):
    """La matriz traspuesta, de 4 por 3."""
    raise NotImplementedError("Falta escribir la función girada")


def independiente(matriz):
    """Una copia de la matriz que no comparte memoria con el original."""
    raise NotImplementedError("Falta escribir la función independiente")


def en_dos(matriz):
    """Los mismos 12 valores, en una matriz de 2 por 6."""
    raise NotImplementedError("Falta escribir la función en_dos")

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# plana es una vista: no copia los datos
assert plana(matriz).shape == (12,)
assert np.shares_memory(plana(matriz), matriz), "plana devuelve una vista: comparte memoria"

# la traspuesta también comparte
assert girada(matriz).shape == (4, 3)
assert np.allclose(girada(matriz)[0], matriz[:, 0])
assert np.allclose(girada(matriz).ravel(), matriz.T.ravel())

# la copia, no
copia = independiente(matriz)
assert not np.shares_memory(copia, matriz), "la copia no puede compartir memoria"
copia[0, 0] = 0.0
assert np.isclose(matriz[0, 0], 46.5), "cambiar la copia no debe tocar el original"

# cambiar la forma sin perder valores
assert en_dos(matriz).shape == (2, 6)
assert np.allclose(en_dos(matriz)[0], [46.5, 13.5, 69.0, 299.0, 22.5, 164.5])

assert np.allclose(en_dos(matriz).ravel(), plana(matriz)), "los 12 valores son los mismos"

print("Práctica completa: todas las comprobaciones pasan.")
