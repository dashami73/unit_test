import unittest
from src.bankaccount import BankAccount
    
class BankAccountTestApp(unittest.TestCase):
    def setUp(self):
        self.account = BankAccount("Brook", 100)
    
    def test_depoit(self):
        self.assertEqual(self.account.deposit(20), 120)
    def test_withdrow(self):
        self.assertEqual(self.account.withdrow(50), 50)
    def test_insefficientFund(self):
        with self.assertRaises(ValueError):
            self.account.withdrow(200)
    def test_depositNegativeValue(self):
        with self.assertRaises(ValueError):
            self.account.deposit(-20)
            
    def test_getBalance(self):
        self.assertEqual(self.account.getBalance(), 100)
    


if __name__ == "__main__":
    unittest.main(verbosity=2)
            

