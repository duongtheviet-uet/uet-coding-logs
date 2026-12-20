def find_most_frequent(arr):
    dem = {}
    for x in arr:
        if x in dem:
            dem[x] += 1
        else:
            dem[x] = 1
    max_dem = max(dem.values())
    for x in arr:
        if dem[x] == max_dem:
            return f"{x} xuat hien nhieu nhat, som nhat, {max_dem} lan"
arr = list(map(int, input().split()))
print(find_most_frequent(arr))