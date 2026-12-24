#Q1: Find the largest element in an array
arr=[12,45,7,89,23]
maximum=arr[0]

for i in arr:
  if i>maximum:
    maximum=i

print("Largest:", maximum)

#OUTPUT:-89
#TIME COMPLEXITY:-O(n)
#SPACE COMPLEXITY:-O(1)
