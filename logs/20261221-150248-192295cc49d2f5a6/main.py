n = int(input())
while n <= 0:
  n = int(input())
ok = True
for i in range(n,2):
  if n % i == 0:
    ok = Flase
    break
print(ok)