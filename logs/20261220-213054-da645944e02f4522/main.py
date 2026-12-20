a = list(map(int, input().split()))
b = []
for x in a:
    if x % 2 != 0:
        b.append(x)
b.sort()
j = 0
for i in range(len(a)):
    if a[i] % 2 != 0:
        a[i] = b[j]
        j += 1
print(*a)

