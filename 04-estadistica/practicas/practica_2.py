"""Práctica 2: Simular una campaña

Módulo Estadística y números aleatorios. Curso de NumPy (CertiDevs).

La directora quiere reservar stock para una campaña: simula la
demanda de varios días con una normal, cuenta los días críticos y
reparte descuentos aleatorios. El generador ya está creado, con
semilla 42; pásaselo a las funciones para que los resultados sean
repetibles.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python practicas/practica_2.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

rng = np.random.default_rng(42)


def demanda(rng, media, desvio, dias):
    """Una muestra normal de `dias` días con esa media y desviación."""
    raise NotImplementedError("Falta escribir la función demanda")



def dias_criticos(demanda, umbral):
    """Cuántos días tienen una demanda mayor que `umbral`."""
    raise NotImplementedError("Falta escribir la función dias_criticos")



def descuentos_aleatorios(rng, n):
    """`n` descuentos entre 0,05 y 0,20, redondeados a dos decimales."""
    raise NotImplementedError("Falta escribir la función descuentos_aleatorios")


# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# forma de la demanda
assert demanda(rng, 120.0, 15.0, 30).shape == (30,)

# media de la demanda
assert round(float(round(float(demanda(rng, 120.0, 15.0, 30).mean()), 1)), 6) == 121.7

# días críticos
assert dias_criticos(demanda(rng, 120.0, 15.0, 30), 140.0) == 0

# cinco descuentos
assert np.allclose(descuentos_aleatorios(rng, 5), np.array([0.12, 0.11, 0.1 , 0.14, 0.1 ]))

# descuento mínimo
assert round(float(descuentos_aleatorios(rng, 5).min()), 6) == 0.06

# descuento máximo
assert round(float(descuentos_aleatorios(rng, 5).max()), 6) == 0.2

assert ((d := demanda(rng, 120.0, 15.0, 30)) >= 0).all(), "la demanda no puede ser negativa"

assert ((ds := descuentos_aleatorios(rng, 200)) >= 0.05).all() and ((ds <= 0.20).all()), "los descuentos deben quedar entre 0,05 y 0,20"

print("Práctica completa: todas las comprobaciones pasan.")
