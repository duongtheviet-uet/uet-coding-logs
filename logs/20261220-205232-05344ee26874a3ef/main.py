arr = list(map(int, input().split()))
y = 0
for x in set(arr):
    dem = arr.count(x)
    if dem != x:
        y += abs(dem - x)
print(y)
