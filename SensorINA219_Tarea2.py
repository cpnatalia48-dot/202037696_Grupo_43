# Inicialización de variables
voltios = 23            # Valor inicial de voltaje
chequeo_baterias = True # Bandera de control del bucle
ciclos = 0              # Contador de ciclos
max_ciclos = 50         # Número máximo de ciclos


while chequeo_baterias and ciclos < max_ciclos:
    ciclos += 1         # Incremento del contador de ciclos

    if voltios > 30:
        print("PELIGRO: Sobretensión extrema. Fusible abierto.")
        chequeo_baterias = False   # Se detiene el bucle
    elif voltios < 21:
        print("Protección: Desconexión de carga por descarga")
        voltios += 1.0             # Se incrementa para salir del rango bajo
    elif 21 <= voltios < 27.5:     # Ajuste: rango abierto por debajo de 27.5
        print("Protección: Sistema operativo en flotación")
        voltios += 0.2             # Incremento suave
    elif 27.5 <= voltios <= 30:    # Nuevo rango explícito
        print("Protección: Disipador térmico activado")
        voltios -= 1.5             # Reducción controlada
    else:
        # Seguridad extra: si algo inesperado ocurre
        print("Estado desconocido, deteniendo chequeo.")
        chequeo_baterias = False

print("Monitoreo finalizado tras", ciclos, "ciclos.")

