import unittest
from src.my_calculator import Calculator

class test_calculator(unittest.TestCase):
        
    def setUp(self):
        """ This method is 'setUp'"""
        self.calculation = Calculator(8,2)
        
    def test_sum(self):
        """ This method is 'sum'"""
        self.assertEqual(self.calculation.get_sum(), 10, 'The sum is wrong' )
        
    def test_diff(self):
        """ This method is 'diff'"""        
        self.assertEqual(self.calculation.get_diff(), 6, 'The diference is wrong' )
        
    def test_product(self):
        """ This method is 'product'"""       
        self.assertEqual(self.calculation.get_product(), 16, 'The product is wrong' )   

    def test_quotient(self):
        """ This method is 'quotient'"""
        self.assertEqual(self.calculation.get_quotient(), 4, 'The quotient is wrong' )

import sys
class SkipTest(unittest.TestCase):
    @unittest.skip("Unconditionally skip test")
    def test_skip(self):
        self.fail("This test should be skipped")
    
    @unittest.skipIf(sys.version_info < (3, 13), "Required python version >= 3.12")
    def test_skipif(self):     
        import calendar

        self.assertEqual(calendar.Month(10), calendar.OCTOBER)
if __name__ == '__main__':
    unittest.main(verbosity=2)
