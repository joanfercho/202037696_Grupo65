# ============================================================
# Script de Consulta Segura - Sensor Eastron SDM630
# Tarea 3 - Lenguajes Interpretados (Código 202037696)
# Usa método .get() y control numérico de intentos
# ============================================================

# Diccionario anidado
power_sdm = {
    "0x00": {
        "name": "Voltaje L1",
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250,
        "unit": "V",
        "description": "Voltaje fase L1 a neutro"
    },
    "0x06": {
        "name": "Corriente L1",
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100,
        "unit": "A",
        "description": "Corriente fase L1"
    },
    "0x46": {
        "name": "Frecuencia de Red",
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52,
        "unit": "Hz",
        "description": "Frecuencia de la red eléctrica"
    }
}


def consultar_registro(diccionario):
    """
    Interactúa de forma dinámica con el diccionario anidado.
    - Usa el método seguro .get()
    - Acepta dirección hexadecimal o nombre del registro
    - Limita los intentos para evitar desbordamiento de memoria
    """
    max_intentos = 5          # Control numérico de seguridad
    intentos = 0

    print("=" * 60)
    print("  CONSULTA SEGURA DE REGISTROS - EASTRON SDM630")
    print("=" * 60)
    print("Registros disponibles:")
    print("  0x00  →  Voltaje L1")
    print("  0x06  →  Corriente L1")
    print("  0x46  →  Frecuencia de Red")
    print("Escriba 'salir' para terminar.\n")

    try:
        while intentos < max_intentos:
            clave = input(
                "Ingrese dirección hexadecimal o nombre de registro: "
            ).strip()

            # Salida controlada
            if clave.lower() == "salir":
                print("\nConsulta finalizada por el usuario.")
                break

            # Acceso seguro con .get()
            registro = diccionario.get(clave)

            # Si no se encuentra por dirección, se busca por nombre
            if registro is None:
                for k, v in diccionario.items():
                    if v.get("name", "").lower() == clave.lower():
                        registro = v
                        clave = k
                        break

            # Consulta fallida (controlada)
            if registro is None:
                intentos += 1
                print(
                    f"\n[ERROR CONTROLADO] Registro '{clave}' "
                    "no encontrado."
                )
                print(f"Intentos restantes: {max_intentos - intentos}\n")
                continue

            # Consulta exitosa: mostrar especificaciones ordenadas
            print("\n--- Especificaciones del registro ---")
            print(f"Dirección       : {clave}")
            print(f"Nombre          : {registro.get('name', 'N/A')}")
            print(f"Fase            : {registro.get('phase', 'N/A')}")
            print(
                "Formato de datos:"
                f" {registro.get('data_format', 'N/A')}"
            )
            print(
                "Umbral de alarma:"
                f" {registro.get('alarm_threshold', 'N/A')} "
                f"{registro.get('unit', '')}"
            )
            print(f"Unidad          : {registro.get('unit', 'N/A')}")
            print(f"Descripción     : {registro.get('description', 'N/A')}")
            print("------------------------------------\n")

            # Se reinicia el contador tras una consulta exitosa
            intentos = 0

        # Protección contra desbordamiento de memoria
        if intentos >= max_intentos:
            print("\n[PROTECCIÓN] Límite de intentos alcanzado.")
            print("Programa terminado para evitar desbordamiento de memoria.")

    except KeyboardInterrupt:
        print(
            "\n\n[INTERRUPCIÓN] Programa terminado por el usuario "
            "(Ctrl + C)."
        )


def ejecutar_consulta_sdm():
    """Ejecuta la consulta interactiva del diccionario SDM630."""
    consultar_registro(power_sdm)


consultar_registro_sdm = ejecutar_consulta_sdm


# Ejecución del programa
if __name__ == "__main__":
    ejecutar_consulta_sdm()
