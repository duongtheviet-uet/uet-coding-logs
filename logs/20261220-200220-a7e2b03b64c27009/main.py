a = list(map(int, input().replace("[", "").replace("]", "").replace(",", " ").split()))
chan = []
le = []
for x in a:
    if x % 2 == 0:
        chan.append(x)
    else:
        le.append(x)
chan.sort()
le.sort(reverse=True)
ketqua = chan + le
print(*ketqua)