def Gen(n):
    i=1
    ans=[]
    while i<n+1:
        if n%i==0:
            ans.append(i)
        i=i+1
    return ans
def Check(s1,s2):
    k1=len(s1)-1
    k2=len(s2)-1
    while k1>0 and k2>0:
        if s1[k1]==s2[k2]:
            return s1[k1]
        elif s1[k1]>s2[k2]:
            k1=k1-1
        elif s2[k2]>s1[k1]:
            k2=k2-1
    return 1

n2=36
n1=32

s1=Gen(n1)
s2=Gen(n2)

print(s1)
print(s2)


ans=Check(s1,s2)
print(ans)

