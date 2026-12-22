"""Práctica 1: Remuestrear con semilla

Módulo Estadística y números aleatorios. Curso de NumPy (CertiDevs).

Simula cuánto puede variar la media del gasto por pedido. El generador
ya está creado, con semilla 7: pásaselo a las funciones y los
resultados serán siempre los mismos.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python practicas/practica_1.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

importes = pd.read_csv(DATOS / "ventas.csv")["importe"].to_numpy()
rng = np.random.default_rng(7)


def medias_muestrales(importes, rng, tamano, veces):
    """La media de `veces` muestras de `tamano` importes, extraídos con reemplazo."""
    raise NotImplementedError("Falta escribir la función medias_muestrales")



def percentiles(medias):
    """Una tupla con el percentil 5 y el percentil 95 de las medias, con dos decimales."""
    raise NotImplementedError("Falta escribir la función percentiles")



def proporcion_supera(medias, umbral):
    """Qué fracción de las medias supera `umbral`, con cuatro decimales."""
    raise NotImplementedError("Falta escribir la función proporcion_supera")


# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# número de medias
assert len(medias := medias_muestrales(importes, rng, 30, 2000)) == 2000

# media de las medias
assert round(float(round(float(np.mean(medias)), 2)), 6) == 68.93

# primera media
assert round(float(round(float(medias[0]), 4)), 6) == 75.9027

# percentiles 5 y 95
assert percentiles(medias) == (51.04, 90.08)

# fracción por encima de 60
assert round(float(proporcion_supera(medias, 60.0)), 6) == 0.762

assert abs(round(float(np.mean(medias)), 2) - round(float(importes.mean()), 2)) < 1.0, "la media de las medias debe rondar la media real"

print("Práctica completa: todas las comprobaciones pasan.")
