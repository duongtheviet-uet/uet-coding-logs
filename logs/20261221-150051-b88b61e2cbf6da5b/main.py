n = int(input())
while n <= 0:
  n = int(input())
if n == 1:
  print("False")
else:
  ok = True
  for i in range(2,n):
    if n % i == 0:
      ok = False
      break
    if ok:
      print("True")
    else:
      print("False")