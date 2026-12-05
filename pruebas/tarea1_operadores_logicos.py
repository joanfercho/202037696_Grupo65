# Código corregido – Caso 5 (Operadores Lógicos)
def validar_seguridad(compuerta_cerrada, motor_detenido):
    # Ambas condiciones deben ser verdaderas para operar
    if compuerta_cerrada and motor_detenido:
        print("Condición segura: Sistema autorizado para mantenimiento.")

# Prueba de funcionamiento
validar_seguridad(True, True)
