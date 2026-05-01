arr=[10,5,8,20,20]
n=len(arr)
largest=float('-inf')
sec_largest=float('-inf')

for num in arr:
    if num>largest:
        sec_largest=largest
        largest=num
    elif num<largest and num>sec_largest:
        sec_largest=num
print(largest)
print(sec_largest)
