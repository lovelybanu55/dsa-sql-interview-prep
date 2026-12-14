class BankAcc:
    def __init__(self,acc_no,acc_balance):
        self.balance=acc_balance
        self.acc_no=acc_no
    def set_balance(self,balance):
        self.balance=balance
    def display(self):
        print("Account Number:",self.acc_no)
        print("Account Balance:",self.balance)
class Bank_two(BankAcc):
    def __init__(self,acc_no,acc_balance):
        super().__init__(acc_no,acc_balance)
        # self.withdraw=withdraw
    def withdraw(self,amount):
        if amount>self.balance:
            print("Insufficient Balance")
        else:
            self.balance-=amount
            print("Withdrawn Amount:",amount)
obj=Bank_two(12345,10000)
obj.display()
obj.set_balance(20000)
obj.display()
obj.withdraw(5000)
obj.display()