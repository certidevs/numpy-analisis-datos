"""Práctica 3: Preparar una columna

Módulo Operaciones y broadcasting. Curso de NumPy (CertiDevs).

Antes de modelar se prepara una columna de importes: se redondea, se recorta a
un rango y se cuenta cuántos valores están cerca de un objetivo y cuántos
superan un umbral. Todo con funciones universales, sin bucles.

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


def redondear(valores, decimales):
    """Los valores redondeados a `decimales`."""
    raise NotImplementedError("Falta escribir la función redondear")


def recortar(valores, minimo, maximo):
    """Los valores contenidos entre `minimo` y `maximo`, sin cambiar de tamaño."""
    raise NotImplementedError("Falta escribir la función recortar")


def cerca(valores, objetivo, tolerancia):
    """Cuántos valores están a no más de `tolerancia` de `objetivo`."""
    raise NotImplementedError("Falta escribir la función cerca")


def altos(valores, umbral):
    """Cuántos valores son mayores o iguales que `umbral`."""
    raise NotImplementedError("Falta escribir la función altos")

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# redondear deja el mismo número de valores
redondeado = redondear(importes, 2)
assert redondeado.shape == importes.shape
assert np.allclose(redondeado[:4], [46.5, 13.5, 69.0, 299.0])
assert np.allclose(redondeado, np.round(importes, 2))

# el recorte no saca valores del rango
recortado = recortar(importes, 20.0, 100.0)
assert recortado.shape == importes.shape
assert recortado.min() == 20.0 and recortado.max() == 100.0

# contar con tolerancia
assert cerca(importes, 50.0, 0.5) == 259
assert cerca(importes, 0.0, 1.0) == 0
assert 0 < cerca(importes, 50.0, 0.5) < len(importes)

# el umbral parte la columna
assert altos(importes, 100.0) == 2821
assert 0 < altos(importes, 100.0) < len(importes)

print("Práctica completa: todas las comprobaciones pasan.")
