num =int(input("Enter a number :"))
temp = num
sum_val=0
digits = len(str(num))
if num<=0:
    print(num,"is not an armstrong number")
else:
 while temp>0:
    d = temp%10
    sum_val += d**digits
    temp//=10

 if sum_val==num:
      print(num, "is an armstrong number")
 else:
      print(num,"is not an armstrong number")
      
