a = tuple(map(int, input().split()))
chan = ()
le = ()
for i in a:
  if i % 2 == 0:
    chan += (i,)
  else:
    le += (i,)
print(chan)
print(le)