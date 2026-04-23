n =int(input("Enter a number :"))

if n<=1:
    print(n, "is not a prime number")
else:
    isPrime = True
    x =int((n**(1/2))+1)
    for i in range(2,x):
        if n%i==0:
            isPrime = False
            break
    if isPrime:
        print(n,"is a prime number")
    else:
        print(n ,"is not a prime number")
        
    
