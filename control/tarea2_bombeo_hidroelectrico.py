# AUTOR: JAVIER ORLANDO SANTANILLA MONCADA
# Lenguajes Interpretados: 202037696_65
"""Control de nivel de un tanque de bombeo hidroeléctrico (Tarea 2).

Escenario 3: sensor de nivel ultrasónico. Restricciones del escenario:

- nivel igual a 0 % o a 100 %: falla de lectura del sensor.
- nivel menor que 15 %: bomba de llenado encendida.
- nivel entre 15 % y 85 %: operación hidráulica normal.
- nivel mayor que 85 %: bomba apagada para evitar rebose.
"""

NIVEL_MINIMO = 0
NIVEL_MAXIMO = 100
NIVEL_BAJO = 15
NIVEL_ALTO = 85
MAX_CICLOS = 30


def leer_nivel_inicial():
    """Solicita el nivel inicial y valida su tipo y su rango físico."""
    while True:
        entrada = input("Ingrese el nivel inicial del tanque (0 - 100 %): ")
        try:
            nivel = float(entrada)
        except ValueError:
            print("  Error: el valor ingresado no es numérico.")
            continue

        if not NIVEL_MINIMO <= nivel <= NIVEL_MAXIMO:
            print(f"  Error: el nivel debe estar entre {NIVEL_MINIMO} % "
                  f"y {NIVEL_MAXIMO} %.")
            continue

        return nivel


def simular_bombeo_hidroelectrico(nivel_inicial, max_ciclos=MAX_CICLOS):
    """Ejecuta el lazo de control y devuelve la causa de salida.

    Devuelve "falla_sensor" si el lazo se detuvo por una lectura en
    0 % o 100 %, o "limite_ciclos" si se agotaron los ciclos.
    """
    nivel = nivel_inicial
    monitoreo = True
    ciclo = 0

    while monitoreo and ciclo < max_ciclos:
        print(f"\nCiclo de muestreo {ciclo + 1}")
        print(f"Nivel registrado: {nivel:g} %")

        if nivel == NIVEL_MINIMO or nivel == NIVEL_MAXIMO:
            print("ERROR: Falla de lectura del sensor")
            monitoreo = False
        elif nivel < NIVEL_BAJO:
            print("Control: Bomba encendida - Nivel bajo")
            nivel += 5
        elif NIVEL_BAJO <= nivel <= NIVEL_ALTO:
            print("Control: Operación hidráulica normal")
            nivel += 2
        else:
            print("Control: Bomba apagada - Tanque lleno")
            nivel -= 4

        ciclo += 1

    if not monitoreo:
        print("\nSimulación finalizada: interrupción por falla del sensor.")
        return "falla_sensor"

    print(f"\nSimulación finalizada: límite de {max_ciclos} "
          "ciclos de muestreo alcanzado.")
    return "limite_ciclos"


def ejecutar_simulacion():
    """Pide el nivel inicial y ejecuta el lazo de control."""
    return simular_bombeo_hidroelectrico(leer_nivel_inicial())


if __name__ == "__main__":
    ejecutar_simulacion()
