# Aporte de Maria Fernanda Avellaneda Lemus (Grupo 43)

Rol: Revisor de Calidad.

Modulos propios, normalizados bajo PEP 8 (4 espacios, snake_case, <= 79 car.):

- `modulos/tarea2_control_presion.py`: control de presion en red de gas (XMLP010BC71F)
- `modulos/tarea3_mapa_mpu6050.py`: mapa de registros MPU6050 (diccionario anidado y `.get()`)
- `modulos/tarea4_filtro_pt100.py`: filtro termico RTD PT100, O(N^2) -> O(N)

Verificacion (ejecutar dentro de esta carpeta):

```bash
python main.py
python -m unittest discover -s tests -v
python -m pycodestyle --max-line-length=79 .
```
