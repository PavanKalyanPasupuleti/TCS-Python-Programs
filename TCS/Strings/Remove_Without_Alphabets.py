s='hello, ravi what are you doing?' 
s=s.lower()
ans=''
for char in s:
    if 'a'<= char<='z':
        ans=ans+char
print(ans)