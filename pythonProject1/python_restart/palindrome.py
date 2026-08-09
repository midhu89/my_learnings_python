s = 'midhun'
k = []
for i in s:
    k.append(i)
#j = k.reverse()
print(k)
l =[]
rev_s = s[::-1]
for i in rev_s:
    l.append(i)
print(l)

if l == k:
    print("Its palindrome")
else:
    print("Its not palindrome")
