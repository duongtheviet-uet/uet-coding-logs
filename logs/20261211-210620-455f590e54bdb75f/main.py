a = list(map(int, input().split()))
d = {'positives':0,'negative':0,'zeros':0}
for x in a:
  if x > 0:
    'positive' += 1
  elif x < 0:
    'negatives' += 1
  elif x = 0:
    'zeros' += 1
print(d)
    