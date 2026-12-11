d1 = eval(input())
d2 = eval(input())
for k in d2:
  if k in d1:
      d1[k] += d2[k]
  else:
      d1[k] = d2[k]
print(dict(sorted(d1.items())))