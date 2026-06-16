class BankAcoount:
    def __init__(self, balance=10000):
        self.__balance__ = balance 
    def deposit(self, amount):
        self.__balance__ += amount
        print("Deposited:",amount)
        print("New Balance :",self.__balance__)
    def withdraw(self, amount):
        if amount > self.__balance__:
            print("Insufficient!")
        else:
            self.__balance__ -=amount
            print("withdrawn:", amount)
            print("Remaining Balance:", self.__balance__)
    def get_balance_(self):
        print("current Balance:", self.__balance__)
acc1 = BankAcoount()
acc2 = BankAcoount()

acc1.deposit(2000)
acc1.withdraw(500)
acc2.deposit(2000)
acc2.withdraw(12000)
acc1.get_balance_()
acc2.get_balance_()

