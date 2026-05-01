arr=[1,2,9,33,32,2,2,2,2,2,2,2,2]
dici={}

for num in arr:
    if num in dici:
        dici[num]=dici[num]+1
    else:
        dici[num]=1
print(dici)