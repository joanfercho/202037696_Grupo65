"""Tarea 2: control de iteraciones del sistema de baterías."""


def simular_control_baterias(
    voltios=25.0,
    max_iteraciones=15,
):
    """Simula el control de batería con un límite de iteraciones."""
    chequeo_baterias = True
    contador = 0

    while chequeo_baterias and contador < max_iteraciones:
        print(
            f"[{contador + 1}] Voltios: {voltios:.1f} -> ",
            end="",
        )

        if voltios > 30:
            print("PELIGRO: Sobretensión extrema. Fusible abierto.")
            chequeo_baterias = False
        elif voltios >= 27.5:
            print("Protección: Disipador térmico activado")
            voltios -= 1.5
        elif voltios >= 21:
            print("Protección: Sistema operativo en flotación")
            voltios += 0.2
        else:
            print("Protección: Desconexión de carga por descarga")
            voltios += 1.0

        contador += 1

    print("\nSimulación finalizada correctamente.")


ejecutar_control_iteraciones = simular_control_baterias
simular_control_iteraciones = simular_control_baterias


if __name__ == "__main__":
    simular_control_baterias()
