"""Tarea 2 - Escenario 2: dosificacion de presion en red de gas natural.

Transductor XMLP010BC71F. Simula el monitoreo continuo de presion con
rangos de operacion mutuamente excluyentes y un corte de seguridad.
"""

PRESION_CRITICA_BAR = 6.0   # ruptura inminente: se aborta el lazo
PRESION_MINIMA_BAR = 2.0    # por debajo: presion insuficiente
PRESION_NOMINAL_MAX_BAR = 4.5  # por encima: purga de emergencia
LECTURAS_MAXIMAS = 10       # limite del bus: maximo de lecturas por ciclo


def auditar_red_gas(presion_inicial):
    """Simula el monitoreo de presion segun el datasheet del fabricante."""
    print("=" * 50)
    print(f" INICIANDO MONITOREO - Presion Inicial: {presion_inicial} Bar")
    print("=" * 50)

    presion = presion_inicial
    for lectura in range(LECTURAS_MAXIMAS):
        print(f"\n[Lectura {lectura + 1}/{LECTURAS_MAXIMAS}] "
              f"Presion actual: {presion:.2f} Bar")

        # 1. Condicion critica: se evalua primero por seguridad
        if presion >= PRESION_CRITICA_BAR:
            print("CRITICO: Ruptura inminente. Abortar.")
            break

        # 2. Rangos de operacion (mutuamente excluyentes)
        if presion < PRESION_MINIMA_BAR:
            print("Accion: Inyectando presion a la red")
            presion += 0.5
        elif presion <= PRESION_NOMINAL_MAX_BAR:
            print("Accion: Flujo nominal estabilizado")
            presion += 0.1
        else:
            print("Accion: Purga de emergencia abierta")
            presion -= 0.8


if __name__ == "__main__":
    auditar_red_gas(1.2)
