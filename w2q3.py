import math
a = int(input("Enter the first number :"))
b = int(input("Enter the second number :"))

if math.gcd(a,b)==1:
    print("The number are relatively prime")
else:
    print("The number are not relativeily prime")
    
