s="hello"
rev=[]
for i in range(len(s)-1,-1,-1):
  rev.append(s[i])
print(rev)  

#OUTPUT:-['o', 'l', 'l', 'e', 'h']
#TIME COMPLEXITY:-O(n)
#SPACE COMPLEXITY:-O(n)
