"""Sistema integrado de control para planta industrial."""

from control.tarea2_autoclave import simular_autoclave
from control.tarea2_destiladora_bioetanol import (
    simular_destiladora_bioetanol,
)
from diccionarios.tarea3_bme680 import consultar_registro
from diccionarios.tarea3_MPU6050 import (
    consultar_registro_mpu,
    registro_mpu,
)
from optimizacion.tarea4_servomotores import (
    procesar_coordenadas_servo_optimizado,
)
from control.tarea2_bombeo_hidroelectrico import ejecutar_simulacion
from diccionarios.tarea3_tuf2000m import ejecutar_consulta_tuf
from optimizacion.tarea4_sobrecorriente import consultar_lectura_corriente


def procesar_servomotores():
    """Procesa los ángulos y muestra cuántos se procesaron."""
    angulos = procesar_coordenadas_servo_optimizado()
    print(f"Ángulos procesados: {len(angulos)}")


EJERCICIOS_POR_FASE = {
    "2": [
        ("Simular autoclave (MAX31855)", simular_autoclave),
        ("Simular bombeo hidroeléctrico (nivel)", ejecutar_simulacion),
        (
            "Simular destiladora de bioetanol (caudal)",
            simular_destiladora_bioetanol,
        ),
    ],
    "3": [
        ("Consultar registros del BME680", consultar_registro),
        ("Consultar registros Modbus del TUF-2000M", ejecutar_consulta_tuf),
        (
            "Consultar registros del sensor MPU6050",
            lambda: consultar_registro_mpu(registro_mpu),
        ),
    ]
}


def mostrar_menu():
    """Muestra las fases disponibles del sistema."""
    print("\n=== Sistema integrado ===")
    for numero, fase in enumerate(EJERCICIOS_POR_FASE, start=1):
        print(f"{numero}. Fase {fase}")
    print("0. Salir")


def ejecutar_fase(fase):
    """Muestra y ejecuta los ejercicios registrados para una fase."""
    ejercicios = EJERCICIOS_POR_FASE[fase]

    while True:
        print(f"\n=== Fase {fase} ===")
        for numero, (nombre, _) in enumerate(ejercicios, start=1):
            print(f"{numero}. {nombre}")
        print("0. Volver")

        opcion = input("Seleccione un ejercicio: ").strip()
        if opcion == "0":
            return

        if opcion.isdigit() and 1 <= int(opcion) <= len(ejercicios):
            ejercicios[int(opcion) - 1][1]()
        else:
            print("Opción no válida.")


def ejecutar_sistema():
    """Ejecuta el menú principal hasta que el usuario salga."""
    opcion = ""

    while opcion != "0":
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        fases = list(EJERCICIOS_POR_FASE)
        if opcion.isdigit() and 1 <= int(opcion) <= len(fases):
            ejecutar_fase(fases[int(opcion) - 1])
        elif opcion != "0":
            print("Opción no válida.")


if __name__ == "__main__":
    ejecutar_sistema()
