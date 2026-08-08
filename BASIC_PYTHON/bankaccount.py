class bankaccount:
    def __init__(self,holder,balance=0):
        self.holder=holder
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
        print(f"new balance:₹{self.balance}")
acc=bankaccount("rahul",5000)
acc.deposit(2000)   
  