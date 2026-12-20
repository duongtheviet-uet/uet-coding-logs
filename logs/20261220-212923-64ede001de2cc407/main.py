n = int(input())
a = []
for x in range(1, n):
    dem = 0
    for i in range(1, x + 1):
        if x % i == 0:
            dem += 1
    if dem > 2:
        a.append(x)
d = []
kq = []
for x in a:
    if len(d) == 0 or x == d[-1] + 1:
        d.append(x)
    else:
        d = [x]
    if len(d) > len(kq):
        kq = d.copy()
print(*kq, sep=", ")
