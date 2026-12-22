"""Práctica 1: Por canal y por ciudad

Módulo Arrays. Curso de NumPy (CertiDevs).

Trabajas con las ventas de dos años (`datos/ventas.csv`). Las
funciones filtran con condiciones y combinan `&` para responder a
preguntas por canal y por ciudad. Rellena las tres funciones con
lo visto hasta este módulo: máscaras booleanas y `&`.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python practicas/practica_1.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv")
importes = ventas["importe"].to_numpy()
canales = ventas["canal"].to_numpy()
ciudades = ventas["ciudad"].to_numpy()
descuentos = ventas["descuento"].to_numpy()


def importe_canal(importes, canales, canal):
    """El importe total vendido por `canal`, como float."""
    raise NotImplementedError("Falta escribir la función importe_canal")



def ventas_tienda_en(importes, canales, ciudades, ciudad):
    """Cuántas filas y cuánto importe suma la tienda en `ciudad`."""
    raise NotImplementedError("Falta escribir la función ventas_tienda_en")



def con_descuento(importes, descuentos):
    """Cuántas filas llevan descuento y qué porcentaje son, con dos decimales."""
    raise NotImplementedError("Falta escribir la función con_descuento")


# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# total de Web
assert round(float(round(importe_canal(importes, canales, "Web"), 2)), 6) == 489197.55

# total de la tienda
assert round(float(round(importe_canal(importes, canales, "Tienda"), 2)), 6) == 123631.32

# tienda en Zaragoza
assert ventas_tienda_en(importes, canales, ciudades, "Zaragoza") == (144, 9543.12)

# tienda en Sevilla
assert ventas_tienda_en(importes, canales, ciudades, "Sevilla") == (156, 11256.86)

# filas con descuento
assert con_descuento(importes, descuentos) == (2913, 23.05)

assert con_descuento(importes, descuentos)[1] < 50, "el porcentaje con descuento debe ser minoritario"

print("Práctica completa: todas las comprobaciones pasan.")
