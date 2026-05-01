f1=0
f2=1
n=9
print(f1,end=' ')
print(f2,end=' ')
for i in range(2,n):
    fib=f1+f2
    f1=f2
    f2=fib
    print(fib,end=' ')