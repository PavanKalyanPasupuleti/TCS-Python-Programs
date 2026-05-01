def rotate(n):
    if n<=9:
        return n
    return n%10+rotate(n//10)

n=221
ans=rotate(n)
print(ans)