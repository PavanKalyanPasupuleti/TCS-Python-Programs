arr=[12,6,9,5,0,-90,2,34]

mn=float('inf')
sec_min=float('inf')

for num in arr:
    if num<mn:
        sec_min=mn
        mn=num
    elif num<sec_min and num>mn:
        sec_min=num
print(mn)
print(sec_min)