# Parent Class
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def show_details(self):
        print(f"Brand: {self.brand}, Model: {self.model}")

    def start_engine(self):
        print(f"{self.brand} {self.model} engine started.")


# Child Class - Car
class Car(Vehicle):
    def open_trunk(self):
        print(f"{self.brand} {self.model} trunk is now open.")


# Child Class - Bike
class Bike(Vehicle):
    def pop_wheelie(self):
        print(f"{self.brand} {self.model} is doing a wheelie!")


# Child Class - Truck
class Truck(Vehicle):
    def load_cargo(self, weight):
        print(f"{self.brand} {self.model} loaded with {weight}kg of cargo.")


# Creating objects
car1 = Car("Toyota", "Camry")
bike1 = Bike("Yamaha", "R15")
truck1 = Truck("Volvo", "FH16")

# Using methods
car1.show_details()
car1.start_engine()
car1.open_trunk()

print()  # separator

bike1.show_details()
bike1.start_engine()
bike1.pop_wheelie()

print()  # separator

truck1.show_details()
truck1.start_engine()
truck1.load_cargo(5000)
