def is_prime(n):
    if n<=1:
        return False
    for i in range (2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True  

def is_pow_of_Two(x):
    return x>0 and (x &(x-1))==0

def is_mersenne_prime(n):
    if not is_prime(n):
        return False
    return is_pow_of_Two(n+1)



num = int (input("Enter the number :"))
if is_mersenne_prime(num):
      print(num,"is mersenne prime")
else:
      print(num,"is not mersenne prime")
