# Encapsulations

class BankAccount:
    def __init__(self,owner,balance):
        self.owner = owner
        self.__balance = balance

    def deposit(self,amount):
        if amount >0:
            self.__balance += amount
            print("Amount Deposited Successfully")

    def get_balance(self):
        return self.__balance

account = BankAccount("SanX",10000)

account.deposit(5000)

print("Account Holder:",account.owner)
print("Account Balance:",account.deposit)