# SCRIPT DE CONSULTA SEGURA - ESCENARIO 1 (BME680)
# Curso: Lenguajes Interpretados - UNAD

mapa_bme680 = {
    "0x60": {
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

def consultar_registros():
    print("--- SISTEMA DE CONSULTA DE MEMORIA BME680 ---")
    intentos_maximos = 3  # Control numérico para evitar desbordamiento en terminal
    intentos = 0

    while intentos < intentos_maximos:
        print(f"\nIntento {intentos + 1} de {intentos_maximos}")
        direccion = input("Ingrese la dirección hexadecimal del registro (ej. 0x60, 0x61, 0x62): ").strip()
        
        # Uso del método seguro .get() para evitar excepciones por claves inexistentes
        resultado = mapa_bme680.get(direccion)
        
        if resultado is not None:
            print(f"\n[ÉXITO] Registro encontrado para {direccion}:")
            for clave, valor in resultado.items():
                print(f"  - {clave}: {valor}")
            break
        else:
            print(f"[ERROR] La dirección '{direccion}' no existe en el mapa de memoria.")
            intentos += 1
            
    if intentos == intentos_maximos:
        print("\n[ADVERTENCIA] Se ha alcanzado el límite máximo de consultas seguras para proteger la memoria de la terminal.")

if __name__ == "__main__":
    consultar_registros()