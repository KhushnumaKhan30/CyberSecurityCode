import math


n = int(input("Enter a number :"))
count =0

for i in range(1,n+1):
     if math.gcd(i,n)==1:
         count+=1

print("Euler toients of" ,n, "is ",count)
