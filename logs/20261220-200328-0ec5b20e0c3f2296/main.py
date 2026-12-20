nums = eval(input())
chan = []
le = []
for x in nums:
    if x % 2 == 0:
        chan.append(x)
    else:
        le.append(x)
chan.sort()
le.sort(reverse=True)
ketqua = chan + le
print(ketqua)