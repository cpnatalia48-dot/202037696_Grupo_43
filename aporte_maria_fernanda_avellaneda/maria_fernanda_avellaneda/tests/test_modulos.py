"""Pruebas de calidad del sistema integrado (unittest)."""

import unittest

from modulos import tarea3_mapa_mpu6050 as mapa
from modulos import tarea4_filtro_pt100 as filtro


def filtro_original(temperaturas):
    """Version O(N^2) de la Tarea 4, usada como referencia."""
    resultado = []
    for i in range(len(temperaturas)):
        suma = 0
        for j in range(0, i + 1):
            suma = suma + temperaturas[j]
        resultado.append(suma / (i + 1))
    return resultado


class PruebasFiltro(unittest.TestCase):
    def test_resultado_identico_al_original(self):
        datos = [110.5, 112.3, 115.8, 111.2, 118.4] * 40
        self.assertEqual(filtro.filtrar_ruido_termico(datos),
                         filtro_original(datos))


class PruebasMapa(unittest.TestCase):
    def test_claves_unicas_y_subclaves(self):
        for datos in mapa.REGISTRO_MPU.values():
            self.assertEqual(set(datos),
                             {"register_name", "bit_mask", "sampling_rate"})

    def test_consulta_valida_y_normalizada(self):
        self.assertEqual(mapa.buscar_registro("0x3d")[0], "0x3D")
        self.assertEqual(mapa.buscar_registro("pwr_mgmt_1")[0], "0x6B")

    def test_consulta_invalida_devuelve_none(self):
        self.assertEqual(mapa.buscar_registro("0x99"), (None, None))


if __name__ == "__main__":
    unittest.main()
