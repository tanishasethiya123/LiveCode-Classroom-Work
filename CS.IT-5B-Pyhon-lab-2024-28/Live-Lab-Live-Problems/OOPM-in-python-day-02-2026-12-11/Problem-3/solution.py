# LiveCode Classroom - Solution
# Batch: CS.IT 5B Pyhon lab 2024-28
# Category: Live Lab Problems
# Question: Problem 3 (Bank Account (Updating Attributes))
# Score: 1/1 (5/5 Test Cases Passed)
# Synced: Friday, December 11, 2026 at 11:38 AM

# Write your Python solution below
class BankAccount():
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)
        print("New Balance:", self.balance)

acc = BankAccount("Tanisha")

acc.deposit(1000)
acc.deposit(800)
