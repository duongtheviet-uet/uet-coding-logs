a = list(map(int, input().split()))
s = 0
for in range(1, len(a) - 1):
    if a[i] > a[i-1] and a[i] > a[i+1]:
        s = s + a[i]
  print(s)