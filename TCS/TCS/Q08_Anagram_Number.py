s1="listen"
s2="silent"
s1_count={}
for ch in s1:
  s1_count[ch]=s1_count.get(ch,0)+1
  s2_count={}
  for ch in s2:
    s2_count[ch]=s2_count.get(ch,0)+1
print(s1_count==s2_count)

#OUTPUT:-True
#TIME COMPLEXITY:-O(n+m)
#SPACE COMPLEXITY:-O(k)
