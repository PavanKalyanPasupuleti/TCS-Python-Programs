n1=115
n2=2000
ans=[]
for i in range(n1,n2+1):
    n=i
    temp=i
    arm=0
    if n<=999:
        while n>0:
            rem=n%10
            arm=arm+rem*rem*rem
            n=n//10
        if arm ==temp:
            ans.append(arm)
    else:
        while n>0:
            rem=n%10
            arm=arm+rem*rem*rem*rem
            n=n//10
        if temp==arm:
            ans.append(arm)
print(ans)