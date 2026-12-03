# AUTOR: JAVIER ORLANDO SANTANILLA MONCADA
# Lenguajes Interpretados: 202037696_65
"""Alertas por sobrecorriente en una subestación (Tarea 4, optimizado).

Escenario 1: la búsqueda lineal O(N) del código original se reemplazó
por un conjunto construido una sola vez, con consultas O(1) en
promedio. El umbral de 25.0 A y el mensaje de alerta no cambian.
"""

UMBRAL_SOBRECORRIENTE_A = 25.0

historial_corriente_a = [1.5, 2.0, 12.8, 4.5, 30.2, 1.1] * 5000

# Índice de acceso directo: se construye una sola vez.
lecturas_registradas = set(historial_corriente_a)


def buscar_valor_critico(valor):
    """Indica si la lectura está registrada y alerta si es crítica."""
    existe = valor in lecturas_registradas
    if existe and valor > UMBRAL_SOBRECORRIENTE_A:
        print("ALERTA DE SOBRECORRIENTE DETECTADA EN LA SUBESTACIÓN: "
              "EL VALOR SUPERA LOS LÍMITES")
    return existe


def consultar_lectura_corriente():
    """Pide una lectura en amperios y la evalúa contra el índice."""
    while True:
        entrada = input("Ingrese la lectura de corriente (A): ").strip()
        try:
            valor = float(entrada)
        except ValueError:
            print("  Error: el valor ingresado no es numérico.")
            continue
        break

    if buscar_valor_critico(valor):
        print(f"Lectura {valor:g} A registrada en el historial.")
    else:
        print(f"Lectura {valor:g} A no registrada en el historial.")


if __name__ == "__main__":
    consultar_lectura_corriente()
