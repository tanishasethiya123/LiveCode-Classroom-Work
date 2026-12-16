# LiveCode Classroom - Solution
# Batch: CS.IT 5B Pyhon lab 2024-28
# Category: Live Lab Problems
# Question: Problem 1 (Vehicle and Car (Single Inheritance))
# Score: 1/1 (5/5 Test Cases Passed)
# Synced: Wednesday, December 16, 2026 at 1:21 PM

# Write your Python solution below
class Vehicle:
    def set_brand(self, brand):
        self.brand = brand

    def show_brand(self):
        print("Brand:", self.brand)

class Car(Vehicle):
    def set_model(self, model):
        self.model = model

    def show_model(self):
        print("Model:", self.model)

my_car = Car()

my_car.set_brand("Toyota")
my_car.set_model("Corolla")

my_car.show_brand()
my_car.show_model()