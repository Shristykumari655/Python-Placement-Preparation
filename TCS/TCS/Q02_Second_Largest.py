#Q2: Find the Second Largest element in this array without using sort()

arr=[10,5,20,8,15]
largest=second=float("-inf")
for i in arr:
  if i>largest:
    second=largest
    largest=i
  elif i>second and i!=largest:
    second=i
print(second)

#OUTPUT:-15
#TIME COMPLEXITY:-O(n)
#SPACE COMPLEXITY:-O(1)
