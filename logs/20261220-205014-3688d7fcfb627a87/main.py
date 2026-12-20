arr = list(map(int, input().split()))
kq = 0
for x in set(arr):
    dem = arr.count(x) + arr.count(x + 1)
    if arr.count(x) > 0 and arr.count(x + 1) > 0:
        if dem > kq:
            kq = dem
print(kq)
