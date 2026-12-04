"""Tarea 4 - Escenario 2: filtrado de ruido termico (RTD PT100).

Promedio acumulado en una sola pasada: O(N) en lugar de O(N^2).
"""

TEMPERATURAS_CALDERA = [110.5, 112.3, 115.8, 111.2, 118.4] * 2000

# Rango de operacion del RTD PT100 (grados Celsius)
TEMP_MIN_C = -200.0
TEMP_MAX_C = 850.0


def filtrar_ruido_termico(temperaturas):
    """Devuelve el promedio acumulado de cada lectura (una sola pasada)."""
    temperaturas_filtradas = []
    suma_acumulada = 0.0

    for indice, lectura in enumerate(temperaturas, start=1):
        if not TEMP_MIN_C <= lectura <= TEMP_MAX_C:
            print(f"ALERTA: lectura {lectura} C fuera del rango del PT100 "
                  f"({TEMP_MIN_C} a {TEMP_MAX_C} C)")
        suma_acumulada += lectura
        temperaturas_filtradas.append(suma_acumulada / indice)

    return temperaturas_filtradas


if __name__ == "__main__":
    resultado = filtrar_ruido_termico(TEMPERATURAS_CALDERA)
    print(f"Lecturas procesadas: {len(resultado)}")
    print(f"Ultimo valor: {resultado[-1]:.4f} C")
