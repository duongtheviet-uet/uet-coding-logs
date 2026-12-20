arr = eval(input())
dem = 0
for x in arr:
    if dem == 0:
        k = x
    if x == k:
        dem += 1
    else:
        dem -= 1
dem = 0
for x in arr:
    if x == k:
        dem += 1
if dem > len(arr) / 2:
    print(k)
else:
    print("not found")
