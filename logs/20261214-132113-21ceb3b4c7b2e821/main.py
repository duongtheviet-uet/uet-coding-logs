a = list(map(int, input().split()))
b = []
s = 0
for x in a:
  s += x
  b.append(s)
print(b)