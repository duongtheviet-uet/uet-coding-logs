a = int(input())
b = int(input())
c = int(input())
d = b**2 - 4*a*c
if a == 0 and b != 0 and c != 0:
    x = -c/b
    print(f"Nghiem x = {x:.2f} ")
else:
  d = b**2 - 4*a*c
  if d < 0:
    print("Vo nghiem")
  if d == 0:
    