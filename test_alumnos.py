import unittest
from leer_alumnos import *
from promedios import *


class Test_leer_alumnos (unittest.TestCase):
    def test_alum_vacio (self):
        m = []
        self.assertEqual(lista_alumnos('alumnos_vacia.csv'),m)
    
    def test_prueba_alum(self):
        m = ['Juana', 'Mariana', 'Carlos']
        self.assertEqual(lista_alumnos('alumnos.csv'),m)

class Test_promedios (unittest.TestCase):
    def test_prom_vacios (self):
        m= []
        self.assertEqual(promedios('alumnos_vacia.csv'),m)

    def test_prueba_prom (self):
        m = [('Juana', 9.0), ('Mariana', 8.0), ('Carlos', 7.0)]
        self.assertEqual(promedios('alumnos.csv'),m)
 
if __name__ == "__main__":
    unittest.main()