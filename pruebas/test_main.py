"""Pruebas del menú principal."""

from main import EJERCICIOS_POR_FASE, ejecutar_sistema


def test_fase_muestra_subopciones_registradas(monkeypatch, capsys):
    ejecutado = []
    ejercicios_fase_2 = [
        ("Primer ejercicio", lambda: ejecutado.append("primero")),
        ("Segundo ejercicio", lambda: ejecutado.append("segundo")),
    ]
    monkeypatch.setitem(EJERCICIOS_POR_FASE, "2", ejercicios_fase_2)
    respuestas = iter(["1", "2", "0", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(respuestas))

    ejecutar_sistema()

    salida = capsys.readouterr().out
    assert "Fase 2" in salida
    assert "1. Primer ejercicio" in salida
    assert "2. Segundo ejercicio" in salida
    assert ejecutado == ["segundo"]


def test_menu_ejecuta_destiladora_y_consulta_mpu6050(monkeypatch, capsys):
    respuestas = iter(["1", "3", "0", "2", "3", "salir", "0", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(respuestas))

    ejecutar_sistema()

    salida = capsys.readouterr().out
    assert "Zona óptima de destilación" in salida
    assert "CONSULTA SEGURA DE REGISTROS - SENSOR MPU6050" in salida
