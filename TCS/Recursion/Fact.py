def find(n):
    if n==1:
        return 1
    else:
        return n*find(n-1)
res=find(3)
print(res)