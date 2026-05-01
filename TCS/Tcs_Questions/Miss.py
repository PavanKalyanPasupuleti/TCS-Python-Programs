arr={1,2,3,5}
n=len(arr)
for i in range(1,n+1):
    if i not  in arr: 
        print('Missig Number:',i)
        break
