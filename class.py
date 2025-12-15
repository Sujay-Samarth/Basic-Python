class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll

    def display(self):
        print(f"Name: {self.name}, Roll: {self.roll}")

# Creating objects
s1 = Student("Alice", 101)
s2 = Student("Bob", 102)

# Calling method
s1.display()
s2.display()

# ---------------------------------------------------------

class BankAccount:
    def __init__(self, holder, balance):
        self.holder = holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{amount} deposited. New balance: {self.balance}")

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            print(f"{amount} withdrawn. Remaining balance: {self.balance}")
        else:
            print("Insufficient funds")

acc1 = BankAccount("John", 1000)
acc1.deposit(500)
acc1.withdraw(400)

