def count_pairs(arr, x):
    dem = 0
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] + arr[j] == x:
                dem += 1
    return dem
arr = list(map(int, input().split()))
x = int(input())
print(count_pairs(arr, x))