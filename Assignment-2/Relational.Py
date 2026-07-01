

#Relational Operators Demonstration 


a,b=map(int,input("Enter two numbers: ").split())
if a < b:
    print(f"{a} is less than {b}")
elif a <= b:
    print(f"{a} is less than or equal to {b}")
elif a > b:
    print(f"{a} is greater than {b}")
elif a >= b:
    print(f"{a} is greater than or equal to {b}")
