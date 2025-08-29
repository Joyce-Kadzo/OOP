# Superhero and Vehicle Classes

This project demonstrates object-oriented programming concepts in Python, including classes, inheritance, polymorphism, and encapsulation through two main activities.

## Project Structure

```
├── superhero.py          # Contains Superhero and FlyingSuperhero classes
├── vehicle.py           # Contains Vehicle, Car, Plane, and Boat classes
└── main.py              # Demonstration script
```

## Activity 1: Superhero Class System

### Base Class: Superhero
The `Superhero` class represents a generic superhero with the following attributes:
- `name`: The superhero's name
- `power`: Their special ability
- `city`: The city they protect

**Methods:**
- `__init__(self, name, power, city)`: Constructor to initialize superhero attributes
- `introduce(self)`: Prints an introduction message

### Subclass: FlyingSuperhero
The `FlyingSuperhero` class inherits from `Superhero` and adds:
- `flight_speed`: The speed at which the hero can fly (in km/h)

**Methods:**
- `__init__(self, name, power, city, flight_speed)`: Extended constructor
- `introduce(self)`: Overrides the base class method to include flight information

### Usage Example
```python
# Creating objects
hero1 = Superhero("KadzoMan", "Invisibility", "Nairobi")
hero2 = FlyingSuperhero("SkyKadzo", "Super Strength", "Mombasa", 250)

# Using methods
hero1.introduce()
hero2.introduce()
```

## Activity 2: Polymorphism Challenge

### Base Class: Vehicle
The `Vehicle` class serves as an abstract base class with:
- `move(self)`: A placeholder method to be implemented by subclasses

### Subclasses
- **Car**: Implements `move()` to print "Driving on the road"
- **Plane**: Implements `move()` to print "Flying in the sky"
- **Boat**: Implements `move()` to print "Sailing on the water"

### Polymorphism Demonstration
```python
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()  # Same method name, different behavior
```

## Key Concepts Demonstrated

1. **Classes and Objects**: Creating blueprints for objects and instantiating them
2. **Inheritance**: Building specialized classes (FlyingSuperhero) from base classes (Superhero)
3. **Polymorphism**: Different classes responding to the same method call in different ways
4. **Encapsulation**: Bundling data and methods that operate on that data within classes
5. **Method Overriding**: Subclasses providing their own implementation of inherited methods

## How to Run

1. Clone or download the project files
2. Run the main script:
   ```bash
   python main.py
   ```

## Expected Output

```
Hi! I am KadzoMan from Nairobi. My power is Invisibility.
I am SkyKadzo, soaring through Mombasa at 250 km/h with my Super Strength power!
Driving on the road 
Flying in the sky 
Sailing on the water 
```

## Extending the Project

You can extend this project by:
- Adding more superhero subclasses with unique abilities
- Creating additional vehicle types
- Implementing more complex behaviors and interactions
- Adding attributes like health points, attack power, or fuel capacity

## Requirements

- Python 3.x (No external dependencies required)
