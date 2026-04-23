def narcissistic_num(n):
     result=[]

     start = 10**(n-1)
     end = 10**n

     for num in range(start, end):
         temp =num
         total =0

         while temp>0:
             digit =temp%10
             total += digit**n
             temp //=10

         if total==num:
             result.append(num)

     return result
n=int(input("Enter value of n :"))
if n<1 and n>9:
    print(" No narcissistic number in this range")
else:
    numbers = narcissistic_num(n)
      


print("Narcissistic numbers are :",end=" ")
for num in numbers:
             print(num, end=",")
             
