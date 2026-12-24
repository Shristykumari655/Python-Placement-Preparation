num=17 
num=int(input("Enter a Number:"))
if num<=1:
  print("Not Prime")
else:
  for i in range(2,num):
   if num%i==0:
    print("Not Prime")
    break
  else:
    print("Prime Number")

#OUTPUT:-PRIME NUMBER
#TIME COMPLEXITY:-O(n)
#SPACE COMPLEXITY:-O(1)
