arr=[-5,-3,-19,-1,-6,3,3,3,3,33,2,22,2,22,2,2,2222]
mx=float('-inf')
mn=float('inf')
for num in arr:
    if num>mx:
        mx=num
    if num<mn:
        mn=num
print(mn)
print(mx)