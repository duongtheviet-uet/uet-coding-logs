a = list(map(int, input().split()))
n = len(a)
d = [1] * n
for i in range(n):
    for j in range(i):
        if a[i] > a[j]:
            d[i] = max(d[i], d[j] + 1)
print(max(d))
