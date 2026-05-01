s='Write a program to find the largest word in a given string'
n=len(s)
l=0
ans=''
count=0
for r in range(n):
    if s[r]==' ':
        if cur!='':
            temp=r-l+1
            if temp>count:
                ans=cur
                temp=count
                cur=''
                l=r
    else:
        cur=cur+s[r]
        l=  
print(cur)

