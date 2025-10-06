class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    
    def get_sum(self):
        return self.a + self.b
    
    def get_diff(self):
        return self.a - self.b
    
    def get_product(self):
        return self.a * self.b
    
    def get_quotient(self):
        '''
        if self.b == 0:
            raise ZeroDivisionError("Dividing by zero error")
        else:
            return self.a / self.b
        '''
        return self.a / self.b
     
    
