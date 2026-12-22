"""Pruebas de la plantilla del simulador."""

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import simulador


def test_las_medias_salen_tantas_como_escenarios():
    rng = np.random.default_rng(1)
    valores = np.arange(1.0, 101.0)
    medias = simulador.medias_muestrales(valores, rng, 10, 25)
    assert medias.shape == (25,)
    assert medias.min() >= valores.min() and medias.max() <= valores.max()


def test_la_misma_semilla_da_las_mismas_medias():
    valores = np.arange(1.0, 101.0)
    una = simulador.medias_muestrales(valores, np.random.default_rng(3), 10, 50)
    otra = simulador.medias_muestrales(valores, np.random.default_rng(3), 10, 50)
    assert np.array_equal(una, otra)


def test_el_resumen_mide_el_centro_y_los_extremos():
    cifras = simulador.resumir(np.array([10.0, 20.0, 30.0, 40.0, 50.0]), 25.0)
    assert cifras["media"] == 30.0
    assert cifras["minimo"] == 10.0
    assert cifras["maximo"] == 50.0
    assert cifras["percentil_5"] == pytest.approx(12.0)
    assert cifras["percentil_95"] == pytest.approx(48.0)
    assert cifras["proporcion_objetivo"] == 0.6


def test_leer_importes_devuelve_un_array(tmp_path):
    ruta = tmp_path / "ventas.csv"
    ruta.write_text("importe\n10.0\n20.5\n", encoding="utf-8")
    valores = simulador.leer_importes(ruta)
    assert isinstance(valores, np.ndarray)
    assert np.allclose(valores, [10.0, 20.5])


def test_leer_importes_avisa_si_falta_la_columna(tmp_path):
    ruta = tmp_path / "ventas.csv"
    ruta.write_text("fecha,canal\n2024-01-01,Web\n", encoding="utf-8")
    with pytest.raises(ValueError, match="importe"):
        simulador.leer_importes(ruta)


def test_el_informe_lleva_su_numero_de_escenarios(tmp_path):
    cifras = simulador.resumir(np.array([1.0, 2.0, 3.0]), 1.5)
    ruta = simulador.escribir_informe(tmp_path / "informe.txt", cifras, 100, 5)
    texto = ruta.read_text(encoding="utf-8")
    assert "Escenarios: 100" in texto
    assert "Semilla: 5" in texto
    assert "media: 2.0" in texto
