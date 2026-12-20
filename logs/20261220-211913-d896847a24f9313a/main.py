import re
s = input()
a = re.findall(r'\d+', s)
tong = 0
for x in a:
    tong += int(x)
tb = tong / len(a)
if tb == int(tb):
    tb = int(tb)
print(tong, tb)

