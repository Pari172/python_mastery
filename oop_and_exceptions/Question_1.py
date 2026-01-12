# ...................................Problem Statement.....................................

'''
    The Secure Bank Vault (Encapsulation & Properties)

    Concept: Private attributes, Getters/Setters, @property.

    Problem: Create a class BankAccount.
            It should have a private attribute _balance (or __balance).
            Users cannot set the balance directly. They must use deposit(amount) and withdraw(amount) methods.
            Use the @property decorator to allow reading the balance.

    Constraint: If a user tries to withdraw more than they have, do not print a message; raise a ValueError. If they try to deposit a negative amount, raise a ValueError.
'''

class BankAccount:
    def __init__(self,balance:float=0.0):
        if balance<0:
            raise ValueError("Initial balance cannot be negative")
        self.__balance=balance
    
    @property
    def balance(self)->float:
        return self.__balance

    def deposit(self,ammount: float)->None:
        if ammount<0:
            raise ValueError("Deposit ammount cannot be negative")
        self.__balance+=ammount

    def withdraw(self,withdraw:float)->None:
        if withdraw<0:
            raise ValueError("Withdrawal ammount cannot be negative")
        if self.__balance<withdraw:
            raise ValueError("Insufficient balance")
        self.__balance-=withdraw

if __name__=="__main__":
    my_account = BankAccount(100.0)

    my_account.deposit(50)
    my_account.withdraw(30)

    try:
        my_account.deposit(-25)
    except ValueError as e:
        print(e)

    try:
        my_account.withdraw(1000)
    except ValueError as e:
        print(e)

    try:
        print(my_account.__balance)
    except AttributeError:
        print("Cannot access private variable '__balance' directly.")
