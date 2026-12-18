# LiveCode Classroom - Solution
# Batch: CS.IT 5B Pyhon lab 2024-28
# Category: Live Lab Problems
# Question: Problem 1 (Valid Integer Input (ValueError))
# Score: 1/1 (2/2 Test Cases Passed)
# Synced: Friday, December 18, 2026 at 10:55 AM

# Write your Python solution below
try:
    num = int(input("Enter your age:"))
    print(f"Age is {num}")
except ValueError:
    print("Invalid")