def monitorear_baterias():
    """Monitorea el estado de las baterías según el nivel de voltaje."""

    voltios = 23.0
    chequeo_baterias = True
    ciclos = 0
    max_ciclos = 50

    while chequeo_baterias and ciclos < max_ciclos:
        ciclos += 1

        if voltios > 30:
            print("PELIGRO: Sobretensión extrema. Fusible abierto.")
            chequeo_baterias = False

        elif voltios < 21:
            print("Protección: Desconexión de carga por descarga.")
            voltios += 1.0

        elif 21 <= voltios < 27.5:
            print("Protección: Sistema operativo en flotación.")
            voltios += 0.2

        elif 27.5 <= voltios <= 30:
            print("Protección: Disipador térmico activado.")
            voltios -= 1.5

        else:
            print("Estado desconocido, deteniendo chequeo.")
            chequeo_baterias = False

    print(f"Monitoreo finalizado tras {ciclos} ciclos.")


if __name__ == "__main__":
    monitorear_baterias()

