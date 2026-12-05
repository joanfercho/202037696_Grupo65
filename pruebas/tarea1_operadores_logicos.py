"""Tarea 1: Caso 5 (operadores lógicos), código corregido."""


def validar_seguridad(compuerta_cerrada, motor_detenido):
    """Autoriza mantenimiento solo si ambas condiciones se cumplen."""
    if compuerta_cerrada and motor_detenido:
        print("Condición segura: Sistema autorizado para mantenimiento.")


if __name__ == "__main__":
    # Prueba de funcionamiento
    validar_seguridad(True, True)
