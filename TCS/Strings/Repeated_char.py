s='Programming Pyyyython'

dici={}

for char in s:
    if char in dici:
        dici[char]=dici[char]+1
    else:
        dici[char]=1
c1=0
ans=char
for key in dici:
    if dici[key]>c1:
        c1=dici[key]
        ans=key
print(dici)
print(ans)