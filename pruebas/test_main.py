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
