for num in range( 2000):
    temp = num
    ans = 0
    k = len(str(num))

    while temp > 0:
        rem = temp % 10
        power = 1
        for j in range(k):
            power *= rem
        ans += power
        temp //= 10

    if ans == num:
        print("Armstrong number:", num)
