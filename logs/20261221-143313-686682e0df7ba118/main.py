n = int(input())
ds = []
for i in range(1,n):
  if n % i == 0:
    ds += i
print(mx(ds))