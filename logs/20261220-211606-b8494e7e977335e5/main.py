import re
s = input()
a = re.findall(r'\d+', s)
tong = 0
for x in a:
    tong += int(x)
print(tong)
print(tong / len(a))
