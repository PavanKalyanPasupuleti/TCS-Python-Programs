arr=[1,2,5,2,3,4,4,5,3,2,2,22,4,4,4,3333,3,3,33,3,3,3,3,33,3,35,1,12,2,2,2,2]

res=set()

for num in arr:
    if num not in res:
        res.add(num)
        print(num)
s=list(res)

ans=[]
n=len(arr)
for i in range(n):
    flag=1
    for j in range(i+1,n):
        if arr[i]==arr[j]:
            flag=0
            break
    if flag==1:
        ans.append(arr[i])
print(ans)
    

print(s)