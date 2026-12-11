a = input().split()
k = int(input())
d = {}
for i in range(0, len(s), 2):
    d[s[i]] = int(s[i+1])
d2 = {}
for key in d:
    if d[key] > k:
        d2[key] = d[key]
print(d2)
      