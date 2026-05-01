n=370
k=0
temp=n
ans=0

while n>0:
    k=k+1
    n=n//10

n=temp
while n>0:
    rem=n%10
    power=1
    for i in range(k):
        power=power*rem
    ans=ans+power
    n=n//10
print(ans)

print(3*3*3)
print(0*0*0)
print(1*1*1)
print(7*7*7)

