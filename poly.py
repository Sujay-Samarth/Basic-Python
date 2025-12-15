class Dog:
    def sound(self):
        return "Bark"

class Cat:
    def sound(self):
        return "Meow"

# Polymorphic function
def make_sound(animal):
    print(animal.sound())

# Using the same function for different objects
dog = Dog()
cat = Cat()

make_sound(dog)   # Output: Bark
make_sound(cat)   # Output: Meow

#Even though dog and cat are different classes, 
# the same function make_sound() works for both — this is polymorphism.

# ✅ Example 2: Polymorphism with Inheritance and Method Overriding

class Vehicle:
    def describe(self):
        print("This is a vehicle.")

class Car(Vehicle):
    def describe(self):
        print("This is a car.")

class Bike(Vehicle):
    def describe(self):
        print("This is a bike.")

# Base class reference can point to child class objects
vehicles = [Car(), Bike(), Vehicle()]

for v in vehicles:
    v.describe()
# Output:
# This is a car.
# This is a bike.
# This is a vehicle.
