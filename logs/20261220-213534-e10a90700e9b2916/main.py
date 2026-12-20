a = list(map(int, input().split()))
k = int(input())
b = []
for x in a:
    if len(str(abs(x))) == k:
        b.append(x)
b.sort()
j = 0
for i in range(len(a)):
    if len(str(abs(a[i]))) == k:
        a[i] = b[j]
        j += 1
print(*a)
