

# Largest Among Three Numbers


a,b,c=map(int,input("Enter three numbers: ").split())
if a > b and a > c:
    print(f"{a} is the largest")
elif b > a and b > c:
    print(f"{b} is the largest")
else:
    print(f"{c} is the largest")