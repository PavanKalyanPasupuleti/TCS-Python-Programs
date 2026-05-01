n=134
rev=0
print('Original Number:',n)
while n>0:
    rem=n%10
    rev=rev*10+rem
    n=n//10
print('Reversed Number:',rev)