s1='programming'
s2='competition'
s1=list(s1)
s2=set(s2)
print(s1)
print(s2)
ans=''
for char in s1:
    if char not in s2:
        ans=ans+char
print(ans)
