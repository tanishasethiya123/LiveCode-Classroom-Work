# LiveCode Classroom - Solution
# Batch: CS.IT 5B Pyhon lab 2024-28
# Category: Live Lab Problems
# Question: Problem 2 (Raising an Exception (raise))
# Score: 1/1 (3/3 Test Cases Passed)
# Synced: Friday, December 18, 2026 at 10:59 AM

# Write your Python solution below
def check_positive(num):
    if num < 0:
        raise ValueError("Number must positive")
        return num

try:
    check_positive(-18)
except ValueError as x:
    print(x) 