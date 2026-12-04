def simular_destiladora_bioetanol(caudal_inicial=10.0, max_ciclos=50):
    """
    Simula el control de flujo en destiladora (flujómetro electromagnético)
    según las condiciones de operación del lote:
    - Caudal mayor a 25: descarta lote por turbulencia (break).
    - Caudal menor a 12: abre electroválvula de entrada (+1.5 L/min).
    - Caudal entre 12 y 18: zona óptima de destilación (+0.1 L/min).
    - Caudal mayor a 18: cierra compuerta por exceso de flujo (-2.0 L/min).
    """
    caudal = caudal_inicial
    monitoreo = True
    ciclo = 0

    while monitoreo and ciclo < max_ciclos:
        if caudal > 25:
            print("VALIDACIÓN: Lote descartado por turbulencia")
            monitoreo = False
            break
        elif caudal < 12:
            print(
                f"Ajuste: Abriendo electroválvula ({caudal:.1f} L/min)"
            )
            caudal += 1.5
        elif 12 <= caudal <= 18:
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
