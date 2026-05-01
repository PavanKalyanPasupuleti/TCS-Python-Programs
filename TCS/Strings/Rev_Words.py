s='hi how are you'
ans=[]
cur=''
for char in s:
    if char==' ':
        if cur!='':
            ans.append(cur)
            cur=''
    else:
        cur=cur+char
if cur!='':
    ans.append(cur)
res=''
for word in ans:
    res=word+' ' +res
print(res)