d = eval(input())
k = int(input())
d2 = {}
for key in d:
    if d[key] > k:
        d2[key] = d[key]
print(d2)
      