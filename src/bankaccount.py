class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
    def deposit(self, amount):
        if amount < 0:
            raise ValueError("Deposit ammount must be positive")
        self.balance += amount
        return self.balance
    def withdrow(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient fund")
        self.balance -= amount
        return self.balance
    def getBalance(self):
        return self.balance
    