def printEven(n):

    if n==1:
        return 
    printEven(n-1)
    if n%2==0:
        print(n)
    


printEven(10)