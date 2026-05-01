s='Hello Welcome to Python!'
cur=''
print(s)
for char in s:
    if 'a' <=char <= 'z' or 'A'<=char<='Z':
        if 'a' <= char <= 'z':
            cur=cur+chr(ord(char)-32)
        else:
            cur=cur+chr(ord(char)+32)
    else:
        cur+=char
print(cur)