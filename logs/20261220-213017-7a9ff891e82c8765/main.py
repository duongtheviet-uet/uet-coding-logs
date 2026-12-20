a = list(map(int, input().split()))
b = []
for i in range(0, len(a), 2):
    b.append(a[i])
b.sort()
j = 0
for i in range(0, len(a), 2):
    a[i] = b[j]
    j += 1
print(a)
