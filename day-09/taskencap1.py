class Wallet:
    def __init__(self, balance=0):
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Error: Deposit amount must be positive.")
            return
        self.__balance += amount
        print(f"Deposited {amount}. New balance: {self.__balance}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Error: Withdraw amount must be positive.")
            return
        if amount > self.__balance:
            print("Error: Insufficient funds.")
            return
        self.__balance -= amount
        print(f"Withdrew {amount}. New balance: {self.__balance}")

    @property
    def balance(self):
        return self.__balance

w = Wallet(1000)
print("Balance:", w.balance)
w.deposit(500)
w.withdraw(200)
w.withdraw(-50)  # invalid
# w.balance = 5000  # AttributeError: can't set attribute (read-only)