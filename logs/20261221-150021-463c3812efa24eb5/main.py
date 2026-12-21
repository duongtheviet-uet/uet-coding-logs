n = int(input())
while n <= 0:
  n = int(input())
if n == 1:
  print("Khong phai so nguyen to")
else:
  ok = True
  for i in range(2,n):
    if n % i == 0:
      ok = False
      break
    if ok:
      print("La so nguyen to")
    else:
      print("Khong phai la so nguyen to")