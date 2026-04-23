def gcd(a,b):
     while b!=0:
         a , b = b, a%b
     return a
x = n = int(input("Enter first number :"))
y = n = int(input("Enter first number :"))

print("GCD is : ",gcd(x,y))
