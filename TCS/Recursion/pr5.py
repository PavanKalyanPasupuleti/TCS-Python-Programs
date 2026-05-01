def printele(arr,n):
    if n<0:
        return 
    printele(arr,n-1)
    print(arr[n])

arr=[1,2,3,4]
printele(arr,len(arr)-1)