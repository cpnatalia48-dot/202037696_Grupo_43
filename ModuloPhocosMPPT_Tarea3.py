import logging
from typing import Any, Dict, Optional

# Configuración del sistema de alertas
logging.basicConfig(
    level=logging.WARNING,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Constantes del sistema
MAX_INTENTOS = 5

# Diccionario maestro de registros MPPT PHOCOS
MPPT_PHOCOS: Dict[str, Dict[str, Any]] = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}

# Índice auxiliar para búsquedas por nombre
NOMBRES_REGISTRO: Dict[str, str] = {
    "PV_ARRAY": "0x10",
    "BATTERY": "0x11",
    "LOAD_RELAY": "0x15",
}


def obtener_registro(
    criterio: str,
) -> tuple[Optional[str], Optional[Dict[str, Any]]]:
    """
    Busca un registro por dirección hexadecimal o nombre de hardware.

    Args:
        criterio: Dirección hexadecimal o nombre del registro.

    Returns:
        Tupla con la dirección y los metadatos asociados.
    """
    registro = MPPT_PHOCOS.get(criterio)

    if registro is not None:
        return criterio, registro

    direccion_mapeada = NOMBRES_REGISTRO.get(criterio)

    if direccion_mapeada is not None:
        return direccion_mapeada, MPPT_PHOCOS.get(direccion_mapeada)

    return None, None


def validar_y_mostrar_registro(
    direccion: str,
    registro: Dict[str, Any],
) -> None:
    """
    Muestra los datos del registro y valida una lectura ingresada
    por el usuario frente al límite máximo permitido.
    """
    print(f"\n--- ESPECIFICACIONES DEL REGISTRO [{direccion}] ---")
    print(
        f"Origen de Hardware : "
        f"{registro['hardware_source']}"
    )
    print(
        f"Valor Máximo Seguro: "
        f"{registro['max_safe_value']}"
    )
    print(
        f"Bandera del Sistema: "
        f"{registro['system_flag']}"
    )

    try:
        valor_entrada = input(
            f"\nIngrese el valor actual leído en "
            f"{direccion}: "
        ).strip()

        valor_num = float(valor_entrada)
        limite_maximo = registro["max_safe_value"]

        if valor_num > limite_maximo:
            logging.warning(
                "¡ALERTA DE SEGURIDAD! "
                "El origen %s (%s) excedió el límite. "
                "Valor: %.2f | Máximo seguro: %.2f",
                registro["hardware_source"],
                direccion,
                valor_num,
                limite_maximo,
            )
        else:
            print(
                "[ESTADO] Operación segura. "
                "El valor está dentro de los límites."
            )

    except ValueError:
        print(
            "[ERROR] Entrada numérica no válida. "
            "Se omite la validación."
        )


def ejecutar_monitoreo() -> None:
    """
    Ejecuta el proceso principal de consulta y validación
    de registros del controlador MPPT.
    """
    print("=" * 60)
    print(
        "CONSULTA DE REGISTROS MPPT PHOCOS "
        "(DALI/MODBUS INTERFACE)"
    )
    print("=" * 60)

    intentos = 0

    while intentos < MAX_INTENTOS:
        intentos += 1

        print(
            f"\n--- Consulta {intentos} "
            f"de {MAX_INTENTOS} ---"
        )

        entrada = input(
            "Ingrese dirección (0x10, 0x11, 0x15) "
            "o nombre (PV_ARRAY, BATTERY, LOAD_RELAY): "
        ).strip().upper()

        direccion, registro = obtener_registro(entrada)

        if registro is not None:
            validar_y_mostrar_registro(
                direccion,
                registro,
            )
        else:
            print(
                "\n[ERROR] Registro no encontrado "
                "en el mapa de memoria."
            )

        if intentos >= MAX_INTENTOS:
            print("\nLímite máximo de consultas alcanzado.")
            print("El programa se cerrará por seguridad.")
            break

        continuar = input(
            "\n¿Desea realizar otra consulta? (S/N): "
        ).strip().upper()

        if continuar != "S":
            print("\nPrograma finalizado por el usuario.")
            break


if __name__ == "__main__":
    ejecutar_monitoreo()