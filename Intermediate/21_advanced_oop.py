"""Topic 21: Advanced object-oriented programming"""


class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance          # _ means "internal, do not touch"

    @property
    def balance(self):                   # read like an attribute
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self._balance += amount

    def __str__(self):                   # special method used by print()
        return f"{self.owner}: {self.balance}"


class SavingsAccount(Account):
    def __init__(self, owner, balance=0, rate=0.02):
        super().__init__(owner, balance)     # reuse the parent setup
        self.rate = rate

    def __str__(self):
        return f"Savings - {super().__str__()}"


accounts = [Account("Lee", 100), SavingsAccount("Kim", 500)]
accounts[0].deposit(50)

# Polymorphism: the same call behaves differently for each class
for account in accounts:
    print(account)

# PRACTICE
# 1. Add a withdraw() method that refuses to go below zero.
# 2. Create Circle and Square classes that both have area().
