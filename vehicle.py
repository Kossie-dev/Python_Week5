class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement this method")
    
class Car(Vehicle):
    def move(self):
        print ("The car is driving on the road.")

class Plane(Vehicle):
    def move(self):
        print("The plane is flying in the sky.")

class Boat(Vehicle):
    def move(self):
        print("The boat is sailing on the water.")

class Bicycle(Vehicle):
    def move(self):
        print("The bicycle is pedaling on the path.")

vehicles = [Car(), Plane(), Boat(), Bicycle()]

print("Demonstrating polymorphism with different vehicles:")
for vehicle in vehicles:
    vehicle.move()
