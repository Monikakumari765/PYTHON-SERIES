class BankAccount:
    def __init__(self, holder, balance=0):
        self.holder = holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"New balance: ₹{self.balance}")

acc = BankAccount("Rahul", 5000)
acc.deposit(2000)
