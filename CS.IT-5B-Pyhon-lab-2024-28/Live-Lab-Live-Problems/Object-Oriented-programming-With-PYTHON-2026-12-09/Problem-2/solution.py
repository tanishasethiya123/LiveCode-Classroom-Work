# LiveCode Classroom - Solution
# Batch: CS.IT 5B Pyhon lab 2024-28
# Category: Live Lab Problems
# Question: Problem 2 (Personal Introduction)
# Score: 1/1 (4/4 Test Cases Passed)
# Synced: Wednesday, December 9, 2026 at 1:37 PM

# Write your Python solution below
class Person:
    name = "Tanisha"
    city = "Indore"

    def introduce(self):
        return f"My name is {self.name} and I live in {self.city}"

obj1 = Person()
print(obj1.introduce())