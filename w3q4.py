import math

def order_module(r,n):
    if math.gcd(r,n)!=1:
        return None

    k=0
    result=0

    while result!=1:
        k+=1
        result = (r**k)%n
    return k

r= int(input("Enter the value of r :"))
n= int(input("Enter the value of n: "))

order_val =order_module(r,n)

if order_val is None:
    print("Order does not exist")
else:
    print ("order of ",r,"module",n ,"is",order_val)

