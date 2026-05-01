s='abcdefghijaa cccyyll'

st=s.split()
ans=float('-inf')
res=''
for word in st:
    n1=len(word)
    n2=len(set(word))
    dif=n1-n2
    if dif>ans:
        ans=dif
        res=word
    print(word,' : ',dif)
print(res)