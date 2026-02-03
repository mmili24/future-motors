import unittest
from future_motors import Esportiu, Camio, EmpresaRent

class TestFase3(unittest.TestCase):
    def test_guanys_totals(self):
        empresa = EmpresaRent()
        
        c1 = Esportiu("A", "Porsche", 1000) # 1 dia = 100€
        c2 = Camio("B", "Man", 5000, 2)     # 1 dia = 50 + (2*20) = 90€
        
        empresa.afegir_vehicle(c1)
        empresa.afegir_vehicle(c2)
        
        guanys = empresa.informe_guanys(1)
        
        # 100 + 90 = 190
        self.assertEqual(guanys, 190, "El càlcul total ha fallat")

if __name__ == '__main__':
    unittest.main()