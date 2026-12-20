n = float(input())
a = list(map(int, input().split()))
dem = 0
for i in range(n - 1, -1, -1):
    if a[i] == 7:
        print(i, end="")
        dem += 1
if dem == 0:
    print("Not found")