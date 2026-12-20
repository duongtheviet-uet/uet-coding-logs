n = int(input())
a = list(map(int, input().split()))
vitri = []
for i in range(n):
    if a[i] == 7:
        vitri.append(i)
if len(vitri) > 0:
    print(*vitri)
else:
    print("Not found")