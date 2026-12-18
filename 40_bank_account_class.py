# Problem 40: Bank Account Class
# Create a BankAccount class with deposit, withdraw and transaction history. Minimum balance of Rs 500 must remain. Show an error for invalid operations and print history at the end.
# Input Operations
# Output History list printed

class BankAccount:
    def __init__(self):
        self.balance = 0
        self.history = []

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit")
            return
        self.balance += amount
        self.history.append(f"Deposited: {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal")
            return
        if self.balance - amount < 500:
            print("Insufficient balance. Minimum Rs 500 must remain.")
            return
        self.balance -= amount
        self.history.append(f"Withdrew: {amount}")

    def show_history(self):
        for entry in self.history:
            print(entry)
        print(f"Final Balance: {self.balance}")

account = BankAccount()
while True:
    operation = input()
    if operation == 'done':
        break
    op, amount = operation.split()
    amount = int(amount)
    if op == 'deposit':
        account.deposit(amount)
    elif op == 'withdraw':
        account.withdraw(amount)
account.show_history()