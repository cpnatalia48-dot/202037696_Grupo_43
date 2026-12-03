"""Tarea 3 - Escenario 2: mapa de registros del sensor MPU6050.

Diccionario anidado: la direccion hexadecimal es la clave unica y cada
registro guarda register_name, bit_mask y sampling_rate.
"""

REGISTRO_MPU = {
    "0x3B": {"register_name": "ACCEL_XOUT_H",
             "bit_mask": 0xFF,
             "sampling_rate": 1000},
    "0x3D": {"register_name": "ACCEL_YOUT_H",
             "bit_mask": 0xE0,
             "sampling_rate": 1000},
    "0x6B": {"register_name": "PWR_MGMT_1",
             "bit_mask": 0x40,
             "sampling_rate": 100},
}

MAX_INTENTOS = 3  # control numerico: maximo de consultas por sesion


def normalizar_direccion(texto):
    """Convierte '3b', '0x3b' o '0X3B' al formato de clave '0x3B'."""
    texto = texto.strip()
    if texto.lower().startswith("0x"):
        texto = texto[2:]
    return "0x" + texto.upper()


def buscar_registro(consulta):
    """Busca por direccion hexadecimal (.get) o por nombre de registro."""
    direccion = normalizar_direccion(consulta)
    registro = REGISTRO_MPU.get(direccion)
    if registro is not None:
        return direccion, registro
    for direccion, datos in list(REGISTRO_MPU.items())[:len(REGISTRO_MPU)]:
        nombre = datos.get("register_name", "")
        if nombre.upper() == consulta.strip().upper():
            return direccion, datos
    return None, None


def mostrar_registro(direccion, datos):
    """Imprime las especificaciones de un registro."""
    print("  Direccion     :", direccion)
    print("  register_name :", datos.get("register_name", "N/D"))
    print("  bit_mask      :", hex(datos.get("bit_mask", 0)))
    print("  sampling_rate :", datos.get("sampling_rate", "N/D"), "Hz")


def consultar_registros():
    """Ciclo interactivo de consulta limitado a MAX_INTENTOS."""
    print("=== CONSULTA DE REGISTROS MPU6050 ===")
    print("Registros validos:", ", ".join(REGISTRO_MPU))
    for intento in range(1, MAX_INTENTOS + 1):
        consulta = input(f"\n[{intento}/{MAX_INTENTOS}] "
                         "Direccion hex o nombre (q = salir): ")
        if consulta.strip().lower() == "q":
            break
        direccion, datos = buscar_registro(consulta)
        if datos is None:
            print("  ERROR: registro no encontrado ->", consulta)
        else:
            mostrar_registro(direccion, datos)
    print("\nSesion finalizada.")


if __name__ == "__main__":
    consultar_registros()
