s='hello python ,welcome to python'
c1=0
cur=''
for char in s:
    if char==' ':
        if cur!='':
            c1=c1+1
            cur=''
    else:
        cur=cur+char
if cur!='':
    c1=c1+1
print(c1)