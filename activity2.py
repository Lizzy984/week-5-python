# Parent class
class Vehicle:
    def move(self):
        pass  # Will be overridden

# Child classes
class Car(Vehicle):
    def move(self):
        print("The car is driving")

class Plane(Vehicle):
    def move(self):
        print("The plane is flying")

class Boat(Vehicle):
    def move(self):
        print("The boat is sailing")

# Using polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()