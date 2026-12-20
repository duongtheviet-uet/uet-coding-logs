def count_occurrences(arr: list,x: int):
    dem = 0
    for i in arr:
        if i == x:
            dem +=1
    return dem
arr = list(map(int, input().split()))
x = int(input())
print(count_occurrences(arr,x))