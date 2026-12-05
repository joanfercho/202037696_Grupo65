# Inicializamos las variables
chequeo_baterias = True
voltios = 25.0
contador = 0
max_iteraciones = 15  # Límite para evitar el bucle infinito

# ESCENARIO 5: Código con control de iteraciones
while chequeo_baterias and contador < max_iteraciones:
    print(f"[{contador + 1}] Voltios: {voltios:.1f} -> ", end="")
    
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
