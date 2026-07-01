#   Problem Statement 
# You are given three classes: 
# • Class A → Superclass 
# • Class B → Subclass of A 
# • Class C → Subclass of B 
# Questions 
# 1. Create Class Hierarchy 
# Create three classes: 
# • A (parent class) 
# • B (inherits from A) 
# • C (inherits from B) 
# 2. Define Methods 
# In each class: 
# • Create 2 methods specific to that class 
# • Create 1 common method (same name in all classes) 
#      This common method must be overridden in classes B and C. 
# 7. Method Call Order 
# Print messages inside constructors (__init__) of A, B, and C 
# → Observe the order of execution when creating an object of class C.

class ClassA:
    def __init__(self):
        self.variable = "Value from Class A"
        print("Constructor of Class A")

    def method_a1(self):
        print("Method A1 from Class A")

    def method_a2(self):
        print("Method A2 from Class A")

    def common_method(self):
        print("Common Method from Class A")

class ClassB(ClassA):
    def __init__(self):
        super().__init__()
        self.variable = "Value from Class B"
        print("Constructor of Class B")

    def method_b1(self):
        print("Method B1 from Class B")

    def method_b2(self):
        print("Method B2 from Class B")

    def common_method(self):
        print("Common Method from Class B")

class ClassC(ClassB):
    def __init__(self):
        super().__init__()
        self.variable = "Value from Class C"
        print("Constructor of Class C")

    def method_c1(self):
        print("Method C1 from Class C")

    def method_c2(self):
        print("Method C2 from Class C")

    def common_method(self):
        print("Common Method from Class C")


# 3. Object Creation and Method Calls 
# Write a main section (driver code) where you: 
# • Create objects of: 
# o Class A 
# o Class B 
# o Class C 
# • Call:
#  All specific methods 
# o The overridden method from each object 

ObjectA = ClassA()
print(ObjectA.method_a1())
print(ObjectA.method_a2())
print(ObjectA.common_method())

ObjectB = ClassB()
print(ObjectB.method_a1())
print(ObjectB.method_a2())
print(ObjectB.method_b1())
print(ObjectB.method_b2())
print(ObjectB.common_method())

ObjectC = ClassC()
print(ObjectC.method_a1())
print(ObjectC.method_a2())
print(ObjectC.method_b1())
print(ObjectC.method_b2())
print(ObjectC.method_c1())
print(ObjectC.method_c2())
print(ObjectC.common_method())


# 4. Superclass Reference Behavior 
# Demonstrate runtime polymorphism: 
# • Assign objects of B and C to a variable referencing class A 
# • Call the overridden method using this reference


obj_a = ObjectB
print(obj_a.common_method())

obj_a = ObjectC
print(obj_a.common_method())


# 5. Access Parent Method 
# Modify the overridden method in: 
# • Class B 
# • Class C 
# Use super() to call the parent class version of the method inside the overridden method. 
# 6. Instance Variables Behavior 
# Repeat the above concept using instance variables: 
# • Define a variable with the same name in classes A, B, and C 
# • Assign different values in each class 
# Then: 
# • Access the variable using: 
# o Objects of each class 
# o A superclass reference


print("Object A Value:", ObjectA.variable)
print("Object B Value:", ObjectB.variable)
print("Object C Value:", ObjectC.variable)
obj_a = ClassC()
print(obj_a.variable)


# 8. Real-World Example 
# Create a hierarchy like: Vehicle → Car → ElectricCar. Implement overridden methods like 
# start_engine() 


class Vehicle: 
    def start_engine(self):
        print("Starting engine of Generic Vehicle")

class Car(Vehicle):
    def start_engine(self):
        print("Starting engine of Car")
        super().start_engine()

class ElectricCar(Car):
    def start_engine(self):
        print("Starting electric engine of Electric Car")
        super().start_engine()
Obj=ElectricCar()
Obj.start_engine()
