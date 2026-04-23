
def is_pow_of_Two(n):
    if n>0 and (n &(n-1))==0:
        return True
    else:
        return False

num = int (input("Enter the number :"))
if is_pow_of_Two(num):
      print(num,"is in the pow of 2^k")
else:
      print(num,"is not in the pow of 2^k")
