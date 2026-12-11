a = input().split()
d = {}
for x in a:
  k, v = x.split(":")
  if k not in d:
      d[k] = []
  d[k].append(v)
print(d)