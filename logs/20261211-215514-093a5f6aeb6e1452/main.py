a = input().split()
k = int(input())
d = {}
for i in range(0, len(a), 2):
    d[a[i]] = int(a[i+1])
d2 = {}
for key in d:
    if d[key] > k:
        d2[key] = d[key]
print(d2)
      