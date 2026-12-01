import logging
from typing import Dict, Any, Optional

# Configuración del sistema de alertas para valores fuera de límites seguros
logging.basicConfig(level=logging.WARNING, format="%(asctime)s - %(levelname)s - %(message)s")

# Diccionario maestro con las sub-claves jerárquicas exigidas por la especificación
MPPT_PHOCOS: Dict[str, Dict[str, Any]] = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False
    }
}

# Índice auxiliar para permitir búsquedas cruzadas por nombre
NOMBRES_REGISTRO: Dict[str, str] = {
    "PV_ARRAY": "0x10",
    "BATTERY": "0x11",
    "LOAD_RELAY": "0x15"
}

def obtener_registro(criterio: str) -> tuple[Optional[str], Optional[Dict[str, Any]]]:
    """
    Busca de manera segura un registro usando su dirección hexadecimal o su nombre de hardware.
    Retorna una tupla con la dirección exacta (str) y los metadatos del registro.
    """
    # Intentar búsqueda directa por dirección (ej. "0X10")
    registro = MPPT_PHOCOS.get(criterio)
    if registro:
        return criterio, registro
        
    # Si no se encuentra, intentar búsqueda por nombre de hardware (ej. "PV_ARRAY")
    direccion_mapeada = NOMBRES_REGISTRO.get(criterio)
    if direccion_mapeada:
        return direccion_mapeada, MPPT_PHOCOS.get(direccion_mapeada)
        
    return None, None

def validar_y_mostrar_registro(direccion: str, registro: Dict[str, Any]) -> None:
    """
    Muestra los metadatos jerárquicos del registro y solicita un valor en tiempo real 
    para evaluar si se encuentra dentro de los límites numéricos de seguridad (max_safe_value).
    """
    print(f"\n--- ESPECIFICACIONES DEL REGISTRO [{direccion}] ---")
    print(f"  Origen de Hardware : {registro.get('hardware_source')}")
    print(f"  Valor Máximo Seguro: {registro.get('max_safe_value')}")
    print(f"  Bandera del Sistema: {registro.get('system_flag')}")
    
    # Simulación de lectura de datos en el registro para validación de seguridad
    try:
        valor_entrada = input(f"Ingrese el valor actual leído en {direccion} para validación: ").strip()
        valor_num = float(valor_entrada)
        
        limite_maximo = registro["max_safe_value"]
        if valor_num > limite_maximo:
            logging.warning(
                f"¡ALERTA DE SEGURIDAD! El origen {registro['hardware_source']} ({direccion}) "
                f"ha excedido el límite. Valor: {valor_num}, Máximo Seguro: {limite_maximo}"
            )
        else:
            print("  [ESTADO]: Operación segura. El valor está dentro de los límites.")
            
    except ValueError:
        print("  [ERROR]: Entrada numérica no válida. Saltando validación de seguridad.")

def ejecutar_monitoreo() -> None:
    """
    Bucle principal del sistema de monitoreo. 
    Controla el flujo de intentos y la salida limpia del programa.
    """
    print("=" * 50)
    print("CONSULTA DE REGISTROS MPPT PHOCOS (DALI/MODBUS INTERFACE)")
    print("=" * 50)

    MAX_INTENTOS = 5
    intentos = 0

    while intentos < MAX_INTENTOS:
        intentos += 1
        print(f"\n--- Consulta {intentos} de {MAX_INTENTOS} ---")
        
        entrada = input("Ingrese dirección (0x10, 0x11, 0x15) o nombre (PV_ARRAY, BATTERY, LOAD_RELAY): ").strip().upper()
        
        direccion, registro = obtener_registro(entrada)
        
        if registro:
            validar_y_mostrar_registro(direccion, registro)
        else:
            print("\n[ERROR] Registro no encontrado en el mapa de memoria del módulo.")
        
        # Si ya se alcanzó el límite, salimos del bucle sin preguntar
        if intentos >= MAX_INTENTOS:
            print("\nLímite máximo de consultas alcanzado.")
            print("El programa se cerrará por seguridad.")
            break
            
        continuar = input("\n¿Desea realizar otra consulta? (S/N): ").strip().upper()
        if continuar != "S":
            print("\nPrograma finalizado por el usuario.")
            break

if __name__ == "__main__":
    ejecutar_monitoreo()
