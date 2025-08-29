#Assignment 1: Design Your Own Class! 
#Create a class representing anything you like (a Smartphone, Book, or even a Superhero!).
#Add attributes and methods to bring the class to life!
#Use constructors to initialize each object with unique values.
#Add an inheritance layer to explore polymorphism or encapsulation.
# Base class: Superhero
class Superhero:
    def __init__(self, name, power, city):
        self.name = name
        self.power = power
        self.city = city

    def introduce(self):
        print(f"Hi! I am {self.name} from {self.city}. My power is {self.power}.")

# Subclass: FlyingSuperhero (inherits from Superhero)
class FlyingSuperhero(Superhero):
    def __init__(self, name, power, city, flight_speed):
        super().__init__(name, power, city)  # Initialize base class attributes
        self.flight_speed = flight_speed

    # Overriding method
    def introduce(self):
        print(f"I am {self.name}, soaring through {self.city} at {self.flight_speed} km/h with my {self.power} power!")

# Creating objects
hero1 = Superhero("KadzoMan", "Invisibility", "Nairobi")
hero2 = FlyingSuperhero("SkyKadzo", "Super Strength", "Mombasa", 250)

# Using methods
hero1.introduce()
hero2.introduce()

#Activity 2: Polymorphism Challenge! 
# Base class: Vehicle
class Vehicle:
    def move(self):
        pass  # Generic placeholder, to be defined in subclasses

# Subclass: Car
class Car(Vehicle):
    def move(self):
        print("Driving on the road ")

# Subclass: Plane
class Plane(Vehicle):
    def move(self):
        print("Flying in the sky ")

# Subclass: Boat
class Boat(Vehicle):
    def move(self):
        print("Sailing on the water ")

# Demonstrate polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()  # Same method name, different behavior
