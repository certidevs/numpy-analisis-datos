"""Práctica 1: Cambios y acumulados

Módulo Operaciones y broadcasting. Curso de NumPy (CertiDevs).

Con la misma tabla de 2024, calcula cuánto cambia cada categoría
entre meses consecutivos, el acumulado del año y cuál es el mes con
más venta global. Cada práctica es independiente: la tabla se
construye con la receta de la lección, cambiando el año a 2024.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python practicas/practica_2.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv")
ventas_2024 = ventas[ventas["fecha"].str.startswith("2024")]
mes = pd.to_datetime(ventas_2024["fecha"]).dt.month
tabla = ventas_2024.groupby(["categoria", mes])["importe"].sum().unstack()
matriz = tabla.sort_index().to_numpy()


def variacion(matriz):
    """El cambio porcentual entre cada mes y el anterior, por categoría."""
    raise NotImplementedError("Falta escribir la función variacion")



def acumulado(matriz):
    """El acumulado mes a mes de cada categoría."""
    raise NotImplementedError("Falta escribir la función acumulado")



def mes_pico(matriz):
    """El número de mes (0 = enero) con más venta entre todas las categorías."""
    raise NotImplementedError("Falta escribir la función mes_pico")


# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# forma de la variación
assert variacion(matriz).shape == (6, 11)

# cambio de enero a febrero, Acampada
assert round(float(round(float(variacion(matriz)[0, 0]), 2)), 6) == -49.34

# acumulado a diciembre
assert np.allclose(acumulado(matriz)[:, -1], np.array([ 57373.36,  63874.22,  51116.97,  55391.42,  60566.13, 109965.46]))

# mes con más venta
assert mes_pico(matriz) == 5

assert np.allclose(acumulado(matriz)[:, -1], matriz.sum(axis=1)), "el acumulado a diciembre debe ser el total de la categoría"

print("Práctica completa: todas las comprobaciones pasan.")
