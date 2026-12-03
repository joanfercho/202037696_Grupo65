# AUTOR: JAVIER ORLANDO SANTANILLA MONCADA
# Lenguajes Interpretados: 202037696_65
"""Mapa de registros Modbus del medidor TUF-2000M (Tarea 3).

Escenario 3: medidor de flujo ultrasónico para hidrocarburos. Cada
dirección es una clave unívoca y sus parámetros de ingeniería son
subclaves de un diccionario anidado. La consulta usa .get() para que
una dirección inexistente no detenga el programa.
"""

MAX_CONSULTAS = 5

modbus_tuf = {
    "0x01": {"unit": "m3/h", "multiplier": 0.1,
             "modbus_type": "Holding"},
    "0x03": {"unit": "m/s", "multiplier": 0.01,
             "modbus_type": "Input"},
    "0x09": {"unit": "m3", "multiplier": 1.0,
             "modbus_type": "Holding"},
}


def consultar_registro(mapa, direccion):
    """Devuelve las subclaves del registro o None si no existe."""
    return mapa.get(direccion)


def ejecutar_consulta_tuf():
    """Consulta interactiva acotada a MAX_CONSULTAS intentos."""
    print("Consulta del mapa de registros Modbus - TUF-2000M")
    print("Direcciones disponibles:", ", ".join(modbus_tuf))
    print(f"Límite de consultas por sesión: {MAX_CONSULTAS}\n")

    consultas = 0
    exitosas = 0
    fallidas = 0

    while consultas < MAX_CONSULTAS:
        mensaje = (f"[{consultas + 1}/{MAX_CONSULTAS}] Dirección "
                   "hexadecimal (o 'fin' para salir): ")
        entrada = input(mensaje).strip().lower()

        if entrada == "fin":
            print("\nConsulta finalizada por el usuario.")
            break

        registro = consultar_registro(modbus_tuf, entrada)

        if registro is not None:
            exitosas += 1
            print(f"  CONSULTA EXITOSA -> registro {entrada}")
            print(f"    unit        : {registro.get('unit')}")
            print(f"    multiplier  : {registro.get('multiplier')}")
            print(f"    modbus_type : {registro.get('modbus_type')}\n")
        else:
            fallidas += 1
            print(f"  CONSULTA FALLIDA -> la dirección '{entrada}' "
                  "no existe en el mapa de registros.\n")

        consultas += 1

    if consultas == MAX_CONSULTAS:
        print(f"\nLímite de {MAX_CONSULTAS} consultas alcanzado. "
              "Sesión cerrada por control de ciclo.")
    print(f"Resumen: {exitosas} consulta(s) exitosa(s) y "
          f"{fallidas} consulta(s) fallida(s).")


if __name__ == "__main__":
    ejecutar_consulta_tuf()
