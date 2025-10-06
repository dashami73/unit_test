import unittest
from src.my_calculator import Calculator

class test_calculator(unittest.TestCase):
    def test_sum(self):
        calculation = Calculator(8,2)
        self.assertEqual(calculation.get_sum(), 10, 'The sum is wrong' )
        
    def test_diff(self):
        calculation = Calculator(8,2)
        self.assertEqual(calculation.get_diff(), 6, 'The diference is wrong' )
        
    def test_product(self):
        calculation = Calculator(8,2)
        self.assertEqual(calculation.get_product(), 16, 'The product is wrong' )   

    def test_quotient(self):
        calculation = Calculator(8,2)
        self.assertEqual(calculation.get_quotient(), 4, 'The quotient is wrong' )


if __name__ == '__main__':
    unittest.main(verbosity=2)
