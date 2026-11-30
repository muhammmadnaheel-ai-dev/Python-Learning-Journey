# Level 2: Intermediate
#Bank Account System: Create a "BankAccount" class with a private balance. Implement deposit, withdrawal, and check-balance methods. Handle invalid inputs using exception handling.


class BankAccount:

    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")

        self.__balance += amount
        print("Amount deposited successfully.")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        if amount > self.__balance:
            raise ValueError("Insufficient balance.")

        self.__balance -= amount
        print("Withdrawal successful.")

    def check_balance(self):
        print("Account Holder:", self.account_holder)
        print("Current Balance:", self.__balance)


account = BankAccount("Ali", 5000)

while True:

    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            amount = float(input("Enter deposit amount: "))
            account.deposit(amount)

        elif choice == 2:
            amount = float(input("Enter withdrawal amount: "))
            account.withdraw(amount)

        elif choice == 3:
            account.check_balance()

        elif choice == 4:
            print("Thank you for using our bank.")
            break

        else:
            print("Invalid choice.")

    except ValueError as error:
        print("Error:", error)




