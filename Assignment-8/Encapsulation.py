# 1. Create a Simple Class 
# Create a class Student with: 
# • Attributes: name, age 
# Create methods to: 
# • Set values 
# • Get values 

class Student:
    def set_values(self, name, age):
        self.name = name
        self.age = age

    def get_values(self):
        print("Name:", self.name)
        print("Age:", self.age)


s = Student()
s.set_values("Hafeez", 22)
s.get_values()

# 2. Validation Using Methods 
# Modify the Student class: 
# • Add validation: 
# o Age should be greater than 0 
# • If invalid, print an error message 

class Student:
    def set_values(self, name, age):
        self.name = name

        if age > 0:
            self.age = age
        else:
            print("Error: Age must be greater than 0")
            self.age = None

    def get_values(self):
        print("Name:", self.name)
        print("Age:", self.age)


s = Student()
s.set_values("Hafeez", -5)
s.get_values()


# 3. Property Decorator 
# Rewrite the Student class using: 
# • @property → to get value 
# • @setter → to set value

class Student:
    def __init__(self):
        self._age = 0

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value > 0:
            self._age = value
        else:
            print("Age must be greater than 0")


s = Student()
s.age = 22
print("Age:", s.age)


# 4. Read-Only Property 
# Create a class Employee with: 
# • id (should not be modified after initialization) 
#      Make it read-only using @property 

class Employee:
    def __init__(self, emp_id):
        self._id = emp_id

    @property
    def id(self):
        return self._id


e = Employee(101)
print("Employee ID:", e.id)


# 5. Bank Account System 
# Create a class BankAccount: 
# • Attributes: 
# o account_holder 
# o balance 
# • Methods: 
# o deposit(amount) 
# o withdraw(amount) 
#      Rules: 
# • Balance should not go negative 
# • Validate withdrawal 


class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposited:", amount)
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
        elif amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            print("Withdrawn:", amount)

    def show_balance(self):
        print("Balance:", self.balance)


acc = BankAccount("Hafeez", 5000)

acc.deposit(1000)
acc.withdraw(2000)
acc.withdraw(5000)
acc.show_balance()


# 6. Internal Variables 
# Create a class where: 
# • Some variables are meant for internal use (prefix with _) 
# • Show that they can still be accessed, but shouldn’t be 

class Demo:
    def __init__(self):
        self.public = "Public Variable"
        self._internal = "Internal Variable"


d = Demo()

print(d.public)
print(d._internal)  # Accessible but should not be used directly


# 7. Computed Property 
# Create a class Rectangle: 
# • Attributes: length, width 
# • Property: area (calculated automatically using @property) 

class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    @property
    def area(self):
        return self.length * self.width


r = Rectangle(10, 5)
print("Area:", r.area)


# 8. Password Validation System 
# Create a class: 
# • Password must: 
# o Be at least 8 characters 
# o Contain a number 


class User:
    def __init__(self):
        self._password = ""

    @property
    def password(self):
        return "********"

    @password.setter
    def password(self, value):
        if len(value) < 8:
            print("Password must be at least 8 characters.")
        elif not any(ch.isdigit() for ch in value):
            print("Password must contain at least one number.")
        else:
            self._password = value
            print("Password set successfully.")


u = User()

u.password = "hello"
u.password = "password"
u.password = "Python123"

print("Password:", u.password)