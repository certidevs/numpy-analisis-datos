"""Plantilla de una carga de datos con reintentos y registro.

Esta carpeta no es una lección: es un esqueleto para copiar a tu proyecto. Lee
un CSV, devuelve las columnas que pidas como arrays y lo deja por escrito: qué
leyó, cuántos valores y si tuvo que reintentar. Ejecutado tal cual funciona;
cópialo y cambia lo que marca `# Cambia esto`.

Lo que conviene conservar de la plantilla:

- Un solo sitio donde se lee: el resto del código trabaja con arrays.
- Los fallos que se arreglan solos (el fichero no está listo) se reintentan;
  los que no (falta una columna) se cuentan una sola vez.
- El registro dice qué pasó, con el nombre del fichero y el número de intentos.
- Nada de `print` para avisar: `logging`, para poder guardar el rastro.

Para ejecutarla desde la carpeta del repositorio:

    uv run python 07-avanzado/plantillas/cargar_arrays.py

Sus pruebas están en `pruebas/`:

    uv run pytest 07-avanzado/plantillas/pruebas
"""

import logging
import time
from pathlib import Path

import numpy as np
import pandas as pd

REGISTRO = logging.getLogger("cargar_arrays")

# Cambia esto: qué fichero y qué columnas necesita tu cálculo.
DATOS = Path(__file__).resolve().parents[2] / "datos"
FICHERO = "ventas.csv"
COLUMNAS = ["categoria", "importe"]


def cargar(ruta, columnas, intentos: int = 3, espera: float = 0.0) -> dict:
    """Las columnas pedidas como arrays, reintentando si el fichero no se puede leer.

    Un `OSError` se reintenta hasta `intentos` veces. Una columna que no está no
    se reintenta nunca: es un error de tu código o del fichero, no del momento.
    """
    ruta = Path(ruta)
    ultimo = None
    for intento in range(1, intentos + 1):
        try:
            tabla = pd.read_csv(ruta)
            faltan = [columna for columna in columnas if columna not in tabla]
            if faltan:
                raise ValueError(f"Faltan columnas en {ruta.name}: {faltan}")
            arrays = {columna: tabla[columna].to_numpy() for columna in columnas}
            REGISTRO.info("Leídos %d valores de %s en el intento %d", len(tabla), ruta.name, intento)
            return arrays
        except OSError as error:
            ultimo = error
            REGISTRO.warning("Intento %d de %d sin poder leer %s: %s", intento, intentos, ruta.name, error)
            if intento < intentos and espera:
                time.sleep(espera)
    raise RuntimeError(f"No se ha podido leer {ruta.name} en {intentos} intentos") from ultimo


def resumen(arrays: dict) -> dict:
    """Una fila por columna numérica: cuántos valores y su suma."""
    filas = {}
    for nombre, valores in arrays.items():
        if np.issubdtype(valores.dtype, np.number):
            filas[nombre] = (len(valores), round(float(valores.sum()), 2))
    return filas


def principal() -> dict:
    """Carga el fichero y escribe su resumen por el registro."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    arrays = cargar(DATOS / FICHERO, COLUMNAS)
    cifras = resumen(arrays)
    for nombre, (cantidad, total) in cifras.items():
        REGISTRO.info("%s: %d valores, %s en total", nombre, cantidad, total)
    return cifras


if __name__ == "__main__":
    print(principal())
