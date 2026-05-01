s='TCS NQT coding questions'
st=[]
cur=''
for char in s:
    if char==' ':
        if cur!='':
            st.append(cur)
            cur=''
    else:
        cur+=char
if cur!='':
    st.append(cur)
ans=''
print(len(ans))
for word in st:
    if len(word)>len(ans):
        ans=word
print(ans)