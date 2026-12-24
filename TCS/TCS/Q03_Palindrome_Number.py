s=123
num= int(input("Enter a number:"))
original=rev
rev=0
while num>0:
  digit=num%10
  rev=(rev*10)+digit
  num=num//10
  if original==rev:
    print("Palindrome Number")
  else:
    print("Not a Palindrome Number")

#OUTPUT:-NOT PALINDROME
#TIME COMPLEXITY:-O(d)
#SPACE COMPLEXITY:-O(1)
