s='maduam'
n=len(s)
k=n//2+1
flag=0
for i in range(k):
    if s[i]!=s[n-1-i]:
        flag=1
        break
if flag==0:
    print('Palindrome')
else:
    print('Not Palindrome')