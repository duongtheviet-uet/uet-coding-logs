a = list(map(int, input().split()))
for i in range(len(a) - 1):
  if a[i] >= a[i+1]:
    print("Tang")
  if a[i] <= a[i+1]:
    print("Giam")
  else:
    print("Vo danh")