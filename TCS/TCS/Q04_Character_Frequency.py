s = "programming"
freq = {}
for i in s:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1
print(freq)

#OUTPUT:-p:1 r:2 o:1 g:2 a:1 m:2 i:1 n:1
#TIME COMPLEXITY:-O(n)
SPACE COMPLEXITY:-O(k)
