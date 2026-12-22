"""Práctica 1: Guardar y volver a leer

Módulo Avanzado. Curso de NumPy (CertiDevs).

Guarda arrays en disco y vuelve a leerlos: uno solo, varios en un mismo
fichero y una matriz escrita como texto. Los ficheros se escriben en una
carpeta temporal, así que no ensucian el repositorio.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python practicas/practica_1.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_1_resuelta.py.
"""

import tempfile
from pathlib import Path

import numpy as np


def ir_y_volver(ruta, matriz):
    """Guarda `matriz` en `ruta` y devuelve lo que se lee."""
    raise NotImplementedError("Falta escribir la función ir_y_volver")


def juntos(ruta, primero, segundo):
    """Guarda los dos arrays en un solo fichero y devuelve una tupla con lo leído."""
    raise NotImplementedError("Falta escribir la función juntos")


def a_texto_y_vuelta(ruta, matriz):
    """Escribe `matriz` como texto separado por comas y devuelve lo leído."""
    raise NotImplementedError("Falta escribir la función a_texto_y_vuelta")

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

matriz = np.arange(1, 13, dtype="float64").reshape(3, 4)
primero = np.array([1.0, 2.0, 3.0])
segundo = np.array([[4.0, 5.0], [6.0, 7.0]])

with tempfile.TemporaryDirectory() as carpeta:
    base = Path(carpeta)

    # un array con su tipo
    ruta = base / "matriz.npy"
    vuelta = ir_y_volver(ruta, matriz)
    assert ruta.exists()
    assert vuelta.shape == (3, 4)
    assert np.array_equal(vuelta, matriz)

    # varios arrays en un fichero
    ruta_doble = base / "pares.npz"
    leidos = juntos(ruta_doble, primero, segundo)
    assert ruta_doble.exists()
    assert np.array_equal(leidos[0], primero)
    assert np.array_equal(leidos[1], segundo)

    # texto con comas
    ruta_texto = base / "matriz.csv"
    vuelta_texto = a_texto_y_vuelta(ruta_texto, matriz)
    assert ruta_texto.exists()
    assert np.allclose(vuelta_texto, matriz)
    assert vuelta_texto.shape == matriz.shape

    assert np.array_equal(vuelta_texto, vuelta), "el texto conserva los valores"

print("Práctica completa: todas las comprobaciones pasan.")
