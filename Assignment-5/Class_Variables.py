# ## 1. Define and Access via Class 
# Create a class with a class variable. 
# • Access and print the variable using the class name

class MyClass:
    class_variable = "Hello, World!"
# Accessing the class variable
print(MyClass.class_variable)


# 2. Access via Object (Instance) 
# Create an object of the class and: 
# • Access the same class variable using the instance 
# • Print the value 

class Myclass:
    class_variable = "Hello, World!"
a=Myclass()
print(a.class_variable)


# 3. Modify Class Variable via Instance 
# Write a program where: 
# • You modify the class variable using an instance 
# • Print the value using: 
# o The instance 
# o The class 

class Myclass:
    class_variable = "Hello, World!"
a=Myclass()
a.class_variable = "New Value"
print(a.class_variable)
print(Myclass.class_variable)

# 4. Modify Class Variable via Class 
# Write a program where: 
# • You modify the class variable using the class name 
# • Print the updated value using: 
# o The class 
# o Multiple instances

class Myclass:
    class_variable = "Hello World"
a=Myclass()
b=Myclass()
Myclass.class_variable = "New Value"
print(Myclass.class_variable)
print(a.class_variable)
print(b.class_variable)


# 5. Class Variable vs Instance Variable 
# Create a class with: 
# • One class variable 
# • One instance variable 
# Demonstrate: 
# • How both are accessed 
# • How modifying one affects the other 

class Myclass:
    company_name = "Tech Corp"
    def __init__(self, employee_name):
        self.employee_name = employee_name
employee1 = Myclass("Alice")
employee2 = Myclass("Bob")
print("Class Variable(Employee 1):", employee1.company_name)
print("Class Variable(Employee 2):", employee2.company_name)
print("Instance Variable (Employee 1):", employee1.employee_name)
print("Instance Variable (Employee 2):", employee2.employee_name)
Myclass.company_name = "New Tech Corp"
print("Updated Class Variable(Employee 1):", employee1.company_name)
print("Updated Class Variable(Employee 2):", employee2.company_name)
employee1.employee_name = "New Alice"
print("Updated Instance Variable(Employee 1):", employee1.employee_name)
print("Updated Instance Variable(Employee 2):", employee2.employee_name)


# 6. Shared Counter Program 
# Create a class Student where: 
# • A class variable keeps track of the number of students created 
# • Every time a new object is created, the counter increases 

class Student:
    student_count = 0  # Class variable to keep track of student count

    def __init__(self, name):
        self.name = name
        Student.student_count += 1  # Increment the student count

# Creating student objects
student1 = Student("Alice")
student2 = Student("Bob")

# Accessing the class variable
print("Total Students:", Student.student_count)


# 7. Configuration Setting Example 
# Create a class where: 
# • A class variable acts as a global configuration (e.g., course_name = "Python 
# Basics") 
# • Access and modify it from different instances

class Course:
    course_name = "Python Basics"
    def __init__(self, instructor):
        self.instructor = instructor
# Creating instances
course1 = Course("Alice")
# Accessing the class variable
print("Course Name (Course 1):", course1.course_name)
# Modifying the class variable
Course.course_name = "Advanced Python"
# Accessing the modified class variable
print("Updated Course Name (Course 1):", course1.course_name)