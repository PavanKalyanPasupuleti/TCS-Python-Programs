def countf(n):
    if n<=9:
        return 1
    return 1+countf(n//10)

    
ans=countf(143)
print(ans)