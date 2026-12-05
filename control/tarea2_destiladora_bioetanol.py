"""Tarea 2: Control de caudal en una destiladora de bioetanol.

Simula el lazo de control de un flujómetro electromagnético que regula
el caudal de entrada de la destiladora, con un límite de ciclos para
evitar bucles infinitos.
"""

CAUDAL_TURBULENCIA = 25
CAUDAL_MINIMO_OPTIMO = 12
CAUDAL_MAXIMO_OPTIMO = 18


def simular_destiladora_bioetanol(caudal_inicial=10.0, max_ciclos=50):
    """Simula el control de flujo de la destiladora según el caudal.

    Condiciones de operación del lote (L/min):

    - Caudal mayor a 25: descarta el lote por turbulencia.
    - Caudal menor a 12: abre la electroválvula de entrada (+1.5).
    - Caudal entre 12 y 18: zona óptima de destilación (+0.1).
    - Caudal mayor a 18: cierra la compuerta por exceso (-2.0).
    """
    caudal = caudal_inicial
    monitoreo = True
    ciclo = 0

    while monitoreo and ciclo < max_ciclos:
        if caudal > CAUDAL_TURBULENCIA:
            print("VALIDACIÓN: Lote descartado por turbulencia")
            monitoreo = False
            break
        elif caudal < CAUDAL_MINIMO_OPTIMO:
            print(
                f"Ajuste: Abriendo electroválvula ({caudal:.1f} L/min)"
            )
            caudal += 1.5
        elif CAUDAL_MINIMO_OPTIMO <= caudal <= CAUDAL_MAXIMO_OPTIMO:
            print(
                f"Ajuste: Zona óptima de destilación ({caudal:.1f} L/min)"
            )
            caudal += 0.1
        else:
            print(
                f"Ajuste: Cerrando compuerta por exceso ({caudal:.1f} L/min)"
            )
            caudal -= 2.0

        ciclo += 1

    if ciclo == max_ciclos:
        print(
            f"AVISO: Límite de {max_ciclos} ciclos alcanzado sin descarte."
        )


if __name__ == "__main__":
    simular_destiladora_bioetanol()
