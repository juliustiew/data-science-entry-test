class Car:
    """
    Task 1
    - Define a class named Car with attributes: make, model, year
    - Initialize these attributes in the __init__ method
    - Add a method named describe_car() that prints information about the car as "Year Make Model"
    """
    
    # Task 1 - __init__ method
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    # Task 1 - describe_car method
    def describe_car(self):
        # Use an f-string to format the output
        print(f"{self.year} {self.make} {self.model}")


# Task 2
# Create an instance of the Car class with the following attributes and call describe_car method:
# - Make: Toyota, Model: Corolla, Year: 2020

print("--- Creating car instance ---")
my_car = Car("Toyota", "Corolla", 2020)

print("--- Calling describe_car() ---")
my_car.describe_car()
# Expected: 2020 Toyota Corolla
