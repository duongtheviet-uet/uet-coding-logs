a = list(map(int, input().split()))
d = 0
for x in a:
  if x not in d:
    d += x
print(d)
  