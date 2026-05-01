s1=(1,2,3,[1,3,4])

print(s1)

s1[3][1]=54

print(s1)

s='madam'
n=len(s)
flag=1
k=n//2+1
for i in range(k):
    if s[i]!=s[n-1-i]:
        flag=0
if flag==1:
    print('Palindrome')
else:
    print('Not Palindrome')