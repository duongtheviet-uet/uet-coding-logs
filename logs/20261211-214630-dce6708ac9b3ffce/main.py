a = list(map(int, input().split()))
try:
  b = list(map(int, input().split()))
else:
  b = []
c = []
for x in a:
  if x in b and x not in c:
    c.append(x)
print(c)
    
