a = list(map(int, input().split()))
d = {}
for x in a:
  if x not in d:
    d[x] = 1
  else:
    d[x] += 1
m = max(d.values())
b = []
for x in d:
  if d[x] == m:
      b.append(x)
print(min(b))