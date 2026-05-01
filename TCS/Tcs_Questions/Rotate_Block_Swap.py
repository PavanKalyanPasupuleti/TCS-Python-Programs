arr=[1,2,3,4,5,6,7]
n=len(arr)
k=7
print(arr)
for i in range(k):
    temp=arr[0]
    for j in range(n-1):
        arr[j]=arr[j+1]
    arr[n-1]=temp
    print(arr)