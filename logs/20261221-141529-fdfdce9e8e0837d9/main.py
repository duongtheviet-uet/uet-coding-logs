a = float(input())
b = float(input())
c = float(input())
d = b**2 - 4*a*c
if a == 0 and b != 0 and c != 0:
    x = -c/b
    print(f"Nghiem x = {x:.2f} ")
else:
  d = b**2 - 4*a*c
  if d < 0:
    print("Vo nghiem")
  if d > 0:
    x1 = (-b+d**0.5)/2*a
    x2 = (-b-d**0.5)/2*a
    if x1 < x2:
      x1, x2 = x2, x1
    print(f"Nghiem x1 = {x1:.2f}, x2 = {x2:.2f}")
    