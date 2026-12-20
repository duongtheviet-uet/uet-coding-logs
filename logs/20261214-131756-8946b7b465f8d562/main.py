a = input().split()
d = {}
for i in range(0, len(a), 2):
  d[a[i+1]] = a[i]
print(d)