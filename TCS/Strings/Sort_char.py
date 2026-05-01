s='welcome'
s=s.split()
print(s)
n=len(s)
for i in range(n):
    for j in range(i+1,n):
        if s[i]>s[j]:
            temp=s[i]
            s[i]=s[j]
            s[j]=temp
print(s)