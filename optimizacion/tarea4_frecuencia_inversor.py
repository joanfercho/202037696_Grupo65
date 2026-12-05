"""Validación iterativa de frecuencia de red para inversores solares."""

FRECUENCIA_MIN_HZ = 59.5
FRECUENCIA_MAX_HZ = 60.5

HISTORIAL_FRECUENCIA_HZ = [60.1, 59.9, 60.0, 59.6, 60.4] * 800


def validar_frecuencia_red(frecuencias_nodo: list[float]) -> bool:
    """Verifica si todas las muestras de frecuencia (Hz) son seguras."""
    estado_valido = True
    for frecuencia_actual in frecuencias_nodo:
        if (
            frecuencia_actual < FRECUENCIA_MIN_HZ
            or frecuencia_actual > FRECUENCIA_MAX_HZ
        ):
            print("DESFASE DETECTADO EN EL INVERSOR SOLAR")
            estado_valido = False
    return estado_valido


def ejecutar_pruebas_frecuencia():
    """Prueba los límites físicos (59.5 a 60.5 Hz) y el historial."""
    print(
        "Prueba nominal (59.5 a 60.5 Hz):",
        validar_frecuencia_red([59.5, 60.0, 60.5]),
    )
    print(
        "Prueba con desfase (59.2 Hz):",
        validar_frecuencia_red([60.0, 59.2, 60.1]),
    )
    print(
        "Prueba con desfase (60.8 Hz):",
        validar_frecuencia_red([60.0, 60.8, 59.9]),
    )
    print(
        f"Historial de {len(HISTORIAL_FRECUENCIA_HZ)} muestras:",
        validar_frecuencia_red(HISTORIAL_FRECUENCIA_HZ),
    )


if __name__ == "__main__":
    ejecutar_pruebas_frecuencia()
