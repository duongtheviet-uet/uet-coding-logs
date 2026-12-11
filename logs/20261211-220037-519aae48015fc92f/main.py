a = list(map(int, input().split()))
Tang = True
Giam = True
for i in range(len(a) - 1):
  if a[i] >= a[i+1]:
    Tang = False
  if a[i] <= a[i+1]:
    Giam = False
if Tang:
    print("Tang")
elif Giam:
    print("Giam")
else:
    print("Vo danh")