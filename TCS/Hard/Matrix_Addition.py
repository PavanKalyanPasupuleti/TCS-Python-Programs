arr1=[[1,2],[3,4]]
arr2=[[5,6],[7,8]]

m=len(arr1)
n=len(arr1[0])

res=[[0,0],[0,0]]

for i in range(m):
    for j in range(n):
        res[i][j]=arr1[i][j]+arr2[i][j]
print(arr1)
print(arr2)

for col in res:
    print(col)
print(res)

print("Resultant Array")

for i in range(m):
    for j in range(n):
        print(res[i][j],end=' '
              )
    print()