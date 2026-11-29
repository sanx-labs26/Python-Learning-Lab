# Bank Account Problem

class BankAccount:
    def __init__(self,balance):
        self.balance = balance

    def deposit(self,amount):
        if amount>0:
            self.balance += amount

    def withdraw(self,amount):
        if amount <=0:
            print("Entet a Valid Amount")
        elif amount > self.balance:
            print("Insufficient Balance")
        else:
            self.balance -= amount

    def display_balance(self):
        print("Remaning Balance:",self.balance)

account = BankAccount(5000)

account.deposit(2000)
account.withdraw(3000)
account.display_balance()