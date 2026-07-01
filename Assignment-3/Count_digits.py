

#######  Count Digits in a Number 


n=int(input("Enter a number: "))
count=0
while n!=0:
    n=n//10
    count+=1
print(f"Number of digits: {count}")