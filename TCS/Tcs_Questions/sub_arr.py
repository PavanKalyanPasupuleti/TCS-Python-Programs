pairs = [(1, 2), (3, 4), (2, 1), (5, 6), (4, 3)]

dici={}
for a,b in pairs:
    if (b,a) in dici:
        print((b,a),'&')