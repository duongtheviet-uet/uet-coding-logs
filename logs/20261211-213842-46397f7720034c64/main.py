a = tuple(map(int, input().split()))
chan = ()
le = ()
for i in a:
  if i % 2 == 0:
    chan(i) += 1
  else:
    le(i) += 1
print(chan)
print(le)