s='welcome to pythonjava acomelanguage'
key='java'
n2=len(key)
n1=len(s)
if n1>0 and n2>0: 
    flag=0
    k=n1-n2+1
    for i in range(k):
        if s[i]==key[0]:
            c1=1
            for j in range(i+1,n2+i):
                if s[j]!=key[c1]:
                    break
                c1+=1
            if c1==n2:
                print('Found at:',i)
                flag=1
                break
    if flag==0:
        print('Substring not Found')
else:
    print('Inputs are not suitable')