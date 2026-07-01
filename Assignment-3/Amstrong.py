n=int(input("Enter a number: "))
digit=len(str(n))
temp=n
result = 0
while n>0:
    remainder=n%10
    result += remainder**digit
    n=n//10
if result == temp:
    print(f"{temp} is an Armstrong number")
else:
    print(f"{temp} is not an Armstrong number")