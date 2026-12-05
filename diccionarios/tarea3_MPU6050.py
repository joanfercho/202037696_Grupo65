"""Tarea 3: Mapa de registros del sensor MPU6050 (I2C).

Cada dirección hexadecimal es una clave del diccionario anidado y sus
parámetros son subclaves. La consulta usa .get() y admite también el
nombre del registro.
"""

MAX_INTENTOS = 5

registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_L",
        "bit_mask": 0xE0,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100,
    },
}


def consultar_registro_mpu(diccionario):
    """Busca registros por dirección o nombre con intentos acotados."""
    intentos = 0

    print("=" * 60)
    print("   CONSULTA SEGURA DE REGISTROS - SENSOR MPU6050")
    print("=" * 60)
    print("Registros disponibles: 0x3B, 0x3D, 0x6B")
    print("Escriba 'salir' para terminar.\n")

    while intentos < MAX_INTENTOS:
        clave = input(
            "Ingrese dirección hexadecimal o nombre de registro: "
        ).strip()

        if clave.lower() == "salir":
            print("\nConsulta finalizada por el usuario.")
            break

        # Acceso seguro con .get()
        registro = diccionario.get(clave)

        # Búsqueda secundaria por nombre si no se dio la dirección hex
        if registro is None:
            for k, v in diccionario.items():
                nombre_reg = v.get("register_name", "").lower()
                if nombre_reg == clave.lower():
                    registro = v
                    clave = k
                    break

        # Control de error si no existe
        if registro is None:
            intentos += 1
            print(f"\n[ERROR CONTROLADO] Registro '{clave}' no encontrado.")
            print(f"Intentos restantes: {MAX_INTENTOS - intentos}\n")
            continue

        # Consulta exitosa mostrando las sub-claves obligatorias
        mascara_raw = registro.get("bit_mask", 0)
        if isinstance(mascara_raw, int):
            mascara_fmt = hex(mascara_raw)
        else:
            mascara_fmt = mascara_raw

        print("\n--- Especificaciones Técnicas del Registro ---")
        print(f"Dirección Hex     : {clave}")
        print(f"register_name     : {registro.get('register_name', 'N/A')}")
        print(f"bit_mask          : {mascara_fmt}")
        print(f"sampling_rate     : {registro.get('sampling_rate', 'N/A')} Hz")
        print("-----------------------------------------------\n")

        intentos = 0  # Reiniciar contador tras éxito

    if intentos >= MAX_INTENTOS:
        print(
            "\n[PROTECCIÓN] Límite de intentos alcanzado. "
            "Programa terminado para evitar desbordamiento."
        )


if __name__ == "__main__":
    consultar_registro_mpu(registro_mpu)
