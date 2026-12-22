"""Pruebas de la plantilla de carga de datos."""

import logging
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import cargar_arrays


def test_devuelve_un_array_por_columna(tmp_path):
    ruta = tmp_path / "ventas.csv"
    ruta.write_text("categoria,importe\nA,10.0\nB,20.5\nB,5.0\n", encoding="utf-8")
    arrays = cargar_arrays.cargar(ruta, ["categoria", "importe"])
    assert list(arrays) == ["categoria", "importe"]
    assert np.allclose(arrays["importe"], [10.0, 20.5, 5.0])
    assert arrays["categoria"].tolist() == ["A", "B", "B"]


def test_una_columna_que_falta_no_se_reintenta(tmp_path):
    ruta = tmp_path / "ventas.csv"
    ruta.write_text("fecha\n2024-01-01\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Faltan columnas"):
        cargar_arrays.cargar(ruta, ["importe"], intentos=3)


def test_un_fichero_que_no_aparece_termina_en_error(tmp_path):
    ruta = tmp_path / "no_esta.csv"
    with pytest.raises(RuntimeError, match="2 intentos"):
        cargar_arrays.cargar(ruta, ["importe"], intentos=2, espera=0.0)


def test_reintenta_hasta_que_el_fichero_esta(monkeypatch, tmp_path):
    ruta = tmp_path / "llega.csv"
    ruta.write_text("importe\n1.5\n", encoding="utf-8")
    llamadas = {"n": 0}
    original = cargar_arrays.pd.read_csv

    def leer(otra_vez):
        llamadas["n"] += 1
        if llamadas["n"] < 3:
            raise OSError("aún no está")
        return original(otra_vez)

    monkeypatch.setattr(cargar_arrays.pd, "read_csv", leer)
    arrays = cargar_arrays.cargar(ruta, ["importe"], intentos=3, espera=0.0)
    assert llamadas["n"] == 3
    assert np.allclose(arrays["importe"], [1.5])


def test_el_registro_cuenta_los_intentos(monkeypatch, tmp_path, caplog):
    ruta = tmp_path / "tarde.csv"
    ruta.write_text("importe\n2.0\n", encoding="utf-8")

    def leer(otra_vez):
        raise OSError("caído")

    monkeypatch.setattr(cargar_arrays.pd, "read_csv", leer)
    with caplog.at_level(logging.WARNING):
        with pytest.raises(RuntimeError):
            cargar_arrays.cargar(ruta, ["importe"], intentos=2, espera=0.0)
    assert caplog.text.count("caído") == 2


def test_el_resumen_solo_mira_las_columnas_numericas(tmp_path):
    ruta = tmp_path / "ventas.csv"
    ruta.write_text("categoria,importe\nA,10.0\nB,20.5\n", encoding="utf-8")
    arrays = cargar_arrays.cargar(ruta, ["categoria", "importe"])
    assert cargar_arrays.resumen(arrays) == {"importe": (2, 30.5)}
