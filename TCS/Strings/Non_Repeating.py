s='Programming'
dici={}
ans=[]
for char in s:
    if char in dici:
        dici[char]=dici[char]+1
    else:
        dici[char]=1
for key in dici:
    if dici[key]==1:
        ans.append(key)
print(ans)
print(dici)