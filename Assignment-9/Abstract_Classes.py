# 1. Abstract and Non-Abstract Methods 
# Create an abstract class: 
# • Inherit from ABC 
# • Define: 
# o At least one abstract method (using @abstractmethod) 
# o At least one normal (non-abstract) method 
#      The abstract method should not have an implementation 
#      The non-abstract method should print a message 

from abc import ABC, abstractmethod

class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass

    def display(self):
        print("This is a non-abstract method.")

# 2. Create a Child Class 
# Create a subclass that: 
# • Inherits from the abstract class 
# • Implements all abstract methods 

class Dog(Animal):

    def sound(self):
        print("Dog barks.")

# 3. Access Non-Abstract Method via Child Object 
# Create an object of the child class and: 
# • Call the non-abstract method from the parent class 
# • Observe how inherited methods work 


d = Dog()

d.display()

# 4. Call Abstract Method Implementation 
# Using the same child object: 
# • Call the implemented version of the abstract method 

d.sound()

# 5. Attempt to Instantiate Abstract Class 
# Try to: 
# • Create an object of the abstract class directly 
#      Observe the error and explain why it happens

a = Animal()

# TypeError: Can't instantiate abstract class Animal with abstract method sound


# 6. Multiple Abstract Methods 
# Modify your abstract class to include: 
# • Two abstract methods 
# Ensure the child class implements both. 

from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass


class Car(Vehicle):

    def start(self):
        print("Car started.")

    def stop(self):
        print("Car stopped.")

# 7. Real-World Example 
# Create an abstract class Shape with: 
# • Abstract method: area() 
# • Non-abstract method: display() 
# Create subclasses like: 
# • Circle 
# • Rectangle

from abc import ABC, abstractmethod
import math

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

    def display(self):
        print("Calculating area of shape.")
class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius
class Rectangle(Shape):

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width
    
# 8. Partial Implementation  
# Create another subclass that: 
# • Does NOT implement all abstract methods 

from abc import ABC, abstractmethod

class Device(ABC):

    @abstractmethod
    def on(self):
        pass

    @abstractmethod
    def off(self):
        pass

class Fan(Device):

    def on(self):
        print("Fan is ON")

    # off() is not implemented

f=Fan()
