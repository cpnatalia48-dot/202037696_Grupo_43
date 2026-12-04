"""Sistema integrado de control industrial - Lenguajes Interpretados.

Uso:
    python main.py                 # demostracion no interactiva
    python main.py --interactivo   # consulta de registros MPU6050
"""

import sys

from modulos import tarea2_control_presion as presion
from modulos import tarea3_mapa_mpu6050 as mapa
from modulos import tarea4_filtro_pt100 as filtro


def demostracion():
    """Ejecuta los tres modulos con datos de ejemplo."""
    print("### MODULO 1: control de presion (XMLP010BC71F)")
    presion.auditar_red_gas(1.2)

    print("\n### MODULO 2: mapa de registros (MPU6050)")
    for consulta in ("0x3D", "PWR_MGMT_1", "0x99"):
        direccion, datos = mapa.buscar_registro(consulta)
        print(f"Consulta {consulta}:")
        if datos is None:
            print("  ERROR: registro no encontrado")
        else:
            mapa.mostrar_registro(direccion, datos)

    print("\n### MODULO 3: filtro termico (RTD PT100)")
    resultado = filtro.filtrar_ruido_termico(
        filtro.TEMPERATURAS_CALDERA)
    print(f"Lecturas procesadas: {len(resultado)}")
    print(f"Ultimo valor: {resultado[-1]:.4f} C")


if __name__ == "__main__":
    if "--interactivo" in sys.argv:
        mapa.consultar_registros()
    else:
        demostracion()
