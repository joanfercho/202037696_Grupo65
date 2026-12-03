# AUTOR: JAVIER ORLANDO SANTANILLA MONCADA
# Lenguajes Interpretados: 202037696_65
"""Pruebas de los módulos de bombeo, TUF-2000M y sobrecorriente.

Se ejecutan desde la raíz del repositorio con cualquiera de estas
opciones:

    python -m pytest
    python -m pruebas.test_modulos_santanilla
"""

import contextlib
import io

from control.tarea2_bombeo_hidroelectrico import (
    simular_bombeo_hidroelectrico,
)
from diccionarios.tarea3_tuf2000m import consultar_registro, modbus_tuf
from optimizacion.tarea4_sobrecorriente import buscar_valor_critico


def ejecutar_en_silencio(funcion, *argumentos):
    """Ejecuta una función y devuelve su resultado y lo que imprimió."""
    salida = io.StringIO()
    with contextlib.redirect_stdout(salida):
        resultado = funcion(*argumentos)
    return resultado, salida.getvalue()


def test_control_detiene_lazo_por_falla_de_sensor():
    resultado, salida = ejecutar_en_silencio(
        simular_bombeo_hidroelectrico, 100)
    assert resultado == "falla_sensor"
    assert "Falla de lectura del sensor" in salida


def test_control_respeta_limite_de_ciclos():
    resultado, salida = ejecutar_en_silencio(
        simular_bombeo_hidroelectrico, 12, 5)
    assert resultado == "limite_ciclos"
    assert salida.count("Ciclo de muestreo") == 5


def test_control_enciende_bomba_con_nivel_bajo():
    _, salida = ejecutar_en_silencio(simular_bombeo_hidroelectrico, 12, 1)
    assert "Bomba encendida" in salida


def test_diccionario_conserva_valores_de_la_guia():
    registro = consultar_registro(modbus_tuf, "0x03")
    assert registro == {"unit": "m/s", "multiplier": 0.01,
                        "modbus_type": "Input"}


def test_diccionario_devuelve_none_si_no_existe():
    assert consultar_registro(modbus_tuf, "0x05") is None


def test_alerta_solo_para_lectura_critica_registrada():
    existe, salida = ejecutar_en_silencio(buscar_valor_critico, 30.2)
    assert existe is True
    assert "ALERTA DE SOBRECORRIENTE" in salida


def test_sin_alerta_para_lectura_normal_o_no_registrada():
    for valor in (12.8, 7.7, 25.0):
        _, salida = ejecutar_en_silencio(buscar_valor_critico, valor)
        assert salida == ""


def test_menu_registra_los_ejercicios_de_santanilla():
    from main import EJERCICIOS_POR_FASE
    nombres = [nombre for ejercicios in EJERCICIOS_POR_FASE.values()
               for nombre, _ in ejercicios]
    assert "Simular bombeo hidroeléctrico (nivel)" in nombres
    assert "Consultar registros Modbus del TUF-2000M" in nombres
    assert "Evaluar lectura de sobrecorriente" in nombres


if __name__ == "__main__":
    pruebas = [funcion for nombre, funcion in sorted(globals().items())
               if nombre.startswith("test_")]
    for prueba in pruebas:
        prueba()
        print(f"OK  {prueba.__name__}")
    print(f"\n{len(pruebas)} pruebas superadas.")
