a = input()
b = input()
c = input()
d = input()
ds = [a, b, c, d]
ds.sort()
for x in ds:
    print("ABCD"[ [a,b,c,d].index(x) ], end=" ")