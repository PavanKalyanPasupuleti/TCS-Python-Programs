def mul(n,i):
    if i>20:
        return

    print(f'{n} * {i} = {n*i}')
    mul(n,i+1)
    
n=2
print(mul(n,1))