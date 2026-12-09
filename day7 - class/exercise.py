class BankAccount:
    def __init__(self, owner_name, balance):
        self.owner_name = owner_name
        self.balance = balance
        print(f"Account: {self.owner_name}")
        print(f"Initial balance: {self.balance}")

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposit: {amount}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= amount
            print(f"Withdraw: {amount}")

    def get_balance(self):
        return self.balance

john = BankAccount("John", 1000000)
john.deposit(500000)
john.withdraw(300000)
print(f"Final balance: {john.get_balance()}") 

jane = BankAccount("Jane", 500000)
jane.deposit(250000)
jane.withdraw(1000000)
print(f"Final balance: {jane.get_balance()}") 