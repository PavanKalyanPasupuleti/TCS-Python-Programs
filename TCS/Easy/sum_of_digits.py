n=143
ans=0
temp=n
while n>0:
    rem=n%10
    ans=ans+rem
    n=n//10


print('Original Number:',temp)
print('Sum of digits of a number:',ans)
