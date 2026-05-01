s="i love you"
cons=0
vow=0
oth=0

charset={'a','e','i','o','u','A','E','I','O','U'}
for char in s:
    if char in charset:
        vow=vow+1
    elif 'a'<=char<='z' or 'A'<=char<='Z':
        cons=cons+1
    else:
        oth=oth+1
print(vow)
print(cons)
print(oth)