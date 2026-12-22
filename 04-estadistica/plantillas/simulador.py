"""Plantilla de una simulación con su informe.

Esta carpeta no es una lección: es un esqueleto para copiar a tu proyecto. Lee
las ventas, simula cuánto puede variar la media del ticket y escribe un informe
de texto y un CSV con las medias. Ejecutado tal cual funciona; cópialo y cambia
lo que marca `# Cambia esto`.

Lo que conviene conservar de la plantilla:

- La semilla en un solo sitio: la simulación se repite y el informe sale igual.
- Los cálculos en funciones, cada una con su nombre, para poder probarlas.
- El resultado escrito en fichero, con su número de escenarios y su semilla.
- Nada escrito a mano: las cifras salen del fichero de datos.

Para ejecutarla desde la carpeta del repositorio:

    uv run python 04-estadistica/plantillas/simulador.py

Sus pruebas están en `pruebas/`:

    uv run pytest 04-estadistica/plantillas/pruebas
"""

from pathlib import Path

import numpy as np
import pandas as pd

# Cambia esto: dónde están tus datos y dónde guardas el informe.
AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"
INFORMES = AQUI / "informes"

# Cambia esto: la pregunta que contestas y cómo la mides.
SEMILLA = 7
TAMANO_MUESTRA = 30
VECES = 5_000
OBJETIVO = 60.0


def leer_importes(ruta: Path) -> np.ndarray:
    """La columna `importe` del CSV como array, avisando si no está."""
    tabla = pd.read_csv(ruta)
    if "importe" not in tabla:
        raise ValueError(f"Falta la columna importe en {Path(ruta).name}")
    return tabla["importe"].to_numpy()


def medias_muestrales(importes: np.ndarray, rng, tamano_muestra: int, veces: int) -> np.ndarray:
    """La media de cada muestra de `tamano_muestra` valores, `veces` veces."""
    filas = rng.integers(0, len(importes), size=(veces, tamano_muestra))
    return importes[filas].mean(axis=1)


def resumir(medias: np.ndarray, objetivo: float) -> dict:
    """Las cifras del informe: centro, extremos, el 90 % central y la proporción."""
    p5, p95 = np.percentile(medias, [5, 95])
    return {
        "media": round(float(medias.mean()), 2),
        "minimo": round(float(medias.min()), 2),
        "maximo": round(float(medias.max()), 2),
        "percentil_5": round(float(p5), 2),
        "percentil_95": round(float(p95), 2),
        "proporcion_objetivo": round(float((medias > objetivo).mean()), 4),
    }


def escribir_informe(ruta: Path, cifras: dict, veces: int, semilla: int) -> Path:
    """El informe en texto, listo para mandar."""
    lineas = [
        "Simulación de la media del importe",
        f"Escenarios: {veces}",
        f"Semilla: {semilla}",
        f"Tamaño de muestra: {TAMANO_MUESTRA}",
        "",
    ]
    lineas += [f"{nombre}: {valor}" for nombre, valor in cifras.items()]
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    return ruta


def principal() -> Path:
    """Ejecuta la simulación y deja el informe en `informes/`."""
    importes = leer_importes(DATOS / "ventas.csv")
    rng = np.random.default_rng(SEMILLA)
    medias = medias_muestrales(importes, rng, TAMANO_MUESTRA, VECES)
    cifras = resumir(medias, OBJETIVO)
    INFORMES.mkdir(parents=True, exist_ok=True)
    np.savetxt(INFORMES / "medias.csv", medias, delimiter=",", header="media", comments="")
    return escribir_informe(INFORMES / "informe.txt", cifras, VECES, SEMILLA)


if __name__ == "__main__":
    print(principal().read_text(encoding="utf-8"))
