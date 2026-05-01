s='alphabets'
vowels={'a','A','E','e','i','I','O','o','U','u'}
ans=''

for char in s:
    if char not in vowels:
        ans=ans+char
print(ans)