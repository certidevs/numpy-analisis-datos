"""Práctica 2: El catálogo como array estructurado (solución)

Módulo Avanzado. Curso de NumPy (CertiDevs).

Carga el catálogo de productos en un array estructurado y trabaja con sus
campos por nombre: el margen de cada producto, cuál es el mejor y cuánto suma
una categoría.

Compruébala con:

    uv run python practicas/soluciones/practica_2_resuelta.py
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

CATALOGO = np.dtype([("producto", "U30"), ("categoria", "U12"),
                     ("precio", "f8"), ("coste", "f8")])


def desde_csv(ruta):
    """El CSV como array estructurado con el tipo `CATALOGO`."""
    productos = pd.read_csv(ruta)
    registro = np.empty(len(productos), dtype=CATALOGO)
    registro["producto"] = productos["producto"].to_numpy()
    registro["categoria"] = productos["categoria"].to_numpy()
    registro["precio"] = productos["precio"].to_numpy()
    registro["coste"] = productos["coste"].to_numpy()
    return registro


def margen(registro):
    """El margen de cada producto (precio menos coste), con dos decimales."""
    return np.round(registro["precio"] - registro["coste"], 2)


def la_mejor(registro):
    """El nombre del producto con más margen."""
    return str(registro["producto"][int(np.argmax(margen(registro)))])


def total_de(registro, categoria):
    """La suma del margen de los productos de `categoria`, con dos decimales."""
    mascara = registro["categoria"] == categoria
    return round(float(margen(registro)[mascara].sum()), 2)


# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

registro = desde_csv(DATOS / "productos.csv")
assert registro.shape == (36,)
assert registro.dtype.names == ("producto", "categoria", "precio", "coste")
assert registro["producto"].dtype.kind == "U"

margenes = margen(registro)
assert margenes.shape == (36,)
assert round(float(margenes.max()), 2) == 112.71
assert round(float(margenes.sum()), 2) == 1314.87

# el producto con más margen y el total de una categoría
assert la_mejor(registro) == "Tienda Cabrales 4P"
assert total_de(registro, "Calzado") == 307.54
assert total_de(registro, "No existe") == 0.0

assert np.allclose(margenes, np.round(registro["precio"] - registro["coste"], 2))

print("Práctica completa: todas las comprobaciones pasan.")
