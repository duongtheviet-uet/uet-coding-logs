a = tuple(map(int, input().split()))
b = int(input())
print(a[b:] + a[:b])
