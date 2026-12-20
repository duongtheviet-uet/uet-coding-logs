a = list(map(int, input().split()))
b = list(map(int, input().split()))
c = a + b
if a[0] <= a[-1]:
    c.sort()
else:
    c.sort(reverse=True)
print(*c)
