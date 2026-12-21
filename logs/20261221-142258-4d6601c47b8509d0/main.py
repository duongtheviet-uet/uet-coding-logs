a = float(input())
b = float(input())
c = float(input())
if b**2 - 4*a*c < 0:
  print("Vo nghiem")
elif b**2 - 4*a*c > 0:
  x1 = (- b + (b**2 - 4*a*c)**0.5) / 2*a
  x2 = (- b - (b**2 - 4*a*c)**0.5) / 2*a
  print(f"Nghiem x1 = {x1:.2f}, x2 = {x2:.2f}")
elif b**2 - 4*a*c == 0:
  print("Hello")