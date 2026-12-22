"""Práctica 2: Huecos y tipos

Módulo Arrays. Curso de NumPy (CertiDevs).

La semana de ventas se guarda completa, pero supón que faltan
algunos importes: las comprobaciones dejan un hueco en
las posiciones 5 y 100. Rellena las funciones para contar los
huecos, calcular la media sin ellos y rellenarlos con un valor.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python practicas/practica_2.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

semana = pd.read_csv(DATOS / "ventas_semana.csv")
importes = semana["importe"].to_numpy()
con_hueco = importes.copy()
con_hueco[5] = np.nan
con_hueco[100] = np.nan


def huecos(valores):
    """Cuántos `nan` hay en el array."""
    raise NotImplementedError("Falta escribir la función huecos")



def media_sin_huecos(valores):
    """La media de los valores que no son `nan`, como float."""
    raise NotImplementedError("Falta escribir la función media_sin_huecos")



def rellenar(valores, relleno):
    """Una copia del array con los `nan` cambiados por `relleno`."""
    raise NotImplementedError("Falta escribir la función rellenar")


# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# huecos encontrados
assert huecos(con_hueco) == 2

# media sin huecos
assert round(float(round(media_sin_huecos(con_hueco), 2)), 6) == 62.29

# hueco del 5 rellenado
assert round(float(rellenar(con_hueco, 0.0)[5]), 6) == 0.0

# hueco del 100 rellenado
assert round(float(rellenar(con_hueco, 0.0)[100]), 6) == 0.0

# longitud tras rellenar
assert len(rellenar(con_hueco, 0.0)) == 141

assert huecos(importes) == 0, "la semana original no tiene huecos"

assert not np.isnan(rellenar(con_hueco, 0.0)).any(), "tras rellenar no queda ningún nan"

print("Práctica completa: todas las comprobaciones pasan.")
