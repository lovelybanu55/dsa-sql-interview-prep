class BankAcc:
    def __init__(self,acc_no,acc_balance):
        self.__balance=acc_balance
        self.__acc_no=acc_no
    def set_balance(self,balance):
        self.__balance=balance
    def display(self):
        print("Account Number:",self.__acc_no)
        print("Account Balance:",self.__balance)
obj=BankAcc(12345,10000)
obj.display()
obj.set_balance(20000)
obj.display()