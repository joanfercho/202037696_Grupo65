"""Pruebas de los módulos revisados en la segunda auditoría PEP 8.

Se ejecutan desde la raíz del repositorio con python -m pytest.
"""

import contextlib
import io

from control.tarea2_control_iteraciones import simular_control_baterias
from control.tarea2_destiladora_bioetanol import (
    simular_destiladora_bioetanol,
)
from diccionarios.tarea3_SDM630 import power_sdm
from optimizacion.tarea4_frecuencia_inversor import (
    HISTORIAL_FRECUENCIA_HZ,
    validar_frecuencia_red,
)
from pruebas.tarea1_operadores_logicos import validar_seguridad


def capturar(funcion, *argumentos):
    """Ejecuta una función y devuelve su resultado y lo que imprimió."""
    salida = io.StringIO()
    with contextlib.redirect_stdout(salida):
        resultado = funcion(*argumentos)
    return resultado, salida.getvalue()


def test_destiladora_descarta_lote_por_turbulencia():
    _, salida = capturar(simular_destiladora_bioetanol, 30.0, 5)
    assert "Lote descartado por turbulencia" in salida
    assert "Límite de" not in salida


def test_destiladora_respeta_limite_de_ciclos():
    _, salida = capturar(simular_destiladora_bioetanol, 15.0, 3)
    assert salida.count("Zona óptima de destilación") == 3
    assert "Límite de 3 ciclos alcanzado" in salida


def test_baterias_abren_fusible_por_sobretension():
    _, salida = capturar(simular_control_baterias, 31.0, 5)
    assert "Fusible abierto" in salida
    assert salida.count("Voltios:") == 1


def test_sdm630_conserva_subclaves_del_registro():
    registro = power_sdm.get("0x46")
    assert registro["unit"] == "Hz"
    assert power_sdm.get("0x99") is None


def test_frecuencia_valida_limites_y_desfase():
    assert capturar(validar_frecuencia_red, [59.5, 60.0, 60.5])[0]
    resultado, salida = capturar(validar_frecuencia_red, [60.0, 59.2])
    assert resultado is False
    assert "DESFASE DETECTADO" in salida
    assert capturar(validar_frecuencia_red, HISTORIAL_FRECUENCIA_HZ)[0]


def test_seguridad_no_autoriza_con_compuerta_abierta():
    _, salida = capturar(validar_seguridad, False, True)
    assert salida == ""
