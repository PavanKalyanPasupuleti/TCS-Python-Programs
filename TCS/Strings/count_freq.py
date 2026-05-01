s='Programming'
dici={}

for char in s:
    if char in dici:
        dici[char]=dici[char]+1
    else:
        dici[char]=1
print(dici)