n = int(input())
d = {}
for i in range(n):
    a = input().split()
    d[a[0]] = int(a[1])
k = int(input())
r = {}
for key in d:
    if d[key] > k:
        r[key] = d[key]
if len(r) == 0:
    print("EMPTY")
else:
    for key in sorted(r):
        print(key, r[key])
      