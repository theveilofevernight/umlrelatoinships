class BankAccount:
    def __init__(self, account_number, initial_balance=0.0):
        # 1. Private attributes (name mangling with __)
        self.__account_number = account_number
        if initial_balance >= 0:
            self.__balance = initial_balance
        else:
            print("Initial balance cannot be negative. Setting balance to 0.0.")
            self.__balance = 0.0

    # 2. Getter for account number (read-only)
    def get_account_number(self):
        return self.__account_number

    # 3. Getter for balance
    def get_balance(self):
        return self.__balance

    # 4. Controlled methods to modify balance
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: {amount}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient funds. Withdrawal denied.")
        else:
            self.__balance -= amount
            print(f"Withdrew: {amount}")


if __name__ == "__main__":
    account = BankAccount("123456789", 1000.0)
    print("Account Number:", account.get_account_number())
    print("Current Balance:", account.get_balance())

    account.deposit(500.0)
    account.withdraw(2000.0)  # Prevented (negative balance)
    account.withdraw(300.0)   # Allowed

    print("Final Balance:", account.get_balance())
