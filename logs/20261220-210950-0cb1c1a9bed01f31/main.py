a = list(map(int, input().split()))
d = [a[0]]
kq = [a[0]]
for i in range(1, len(a)):
    if a[i] > a[i - 1]:
        d.append(a[i])
    else:
        d = [a[i]]
    if len(d) > len(kq):
        kq = d.copy()
print(*kq)
