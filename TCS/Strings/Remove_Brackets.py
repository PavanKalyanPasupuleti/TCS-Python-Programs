s='Write a program to find a word abcdefghijklnvfvfsvnfsjkvnjdnvmnopqrstuvwxyz in a given string which has the highest number of repeated letters'
s=s.split()
print(s)
ans=''
c=0
for word in s:
    print(word)
    n1=len(word)
    n2=len(set(word))
    diff=n1-n2
    if diff>c:
        c=diff
        ans=word

    print(n1)
    print(n2)
    print('Diff:',diff)
print('Finalized Answer: ')
print(ans)
print(c)