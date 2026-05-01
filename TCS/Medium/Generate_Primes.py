n1=2
st=[]
n2=1000
for i in range(n1,n2+1):
    k=i//2+1
    flag=1
    for j in range(2,k):
        if i%j==0:
            flag=0
            break
    if flag==1:
        st.append(i)
print(st)
