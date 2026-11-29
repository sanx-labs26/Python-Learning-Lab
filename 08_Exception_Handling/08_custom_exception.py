# Custom Exceptions

class InsufficientBalanceError(Exception):
    pass

balance = 500
withdraw_amount = int(input("Enter withdrawal amount:"))

try:
    if withdraw_amount>balance:
        raise InsufficientBalanceError("Insufficient Balance")

    balance -= withdraw_amount
    print("Withdrawal Successfully")
    print("Remaining Balance:",balance)

except InsufficientBalanceError as error:
    print(error)