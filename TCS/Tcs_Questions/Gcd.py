def find(a,b):
    while b:
        a,b=b,a%b
    return a

print(find(12,18))