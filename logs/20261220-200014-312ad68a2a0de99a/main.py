import sys
lines = sys.stdin.read().strip().splitlines()
a = []
for line in lines:
    a.extend(map(int, line.split()))
if len(lines) > 1 and len(lines[0].split()) == 1:
    n = int(lines[0])
    if len(a) == n + 1:
        a = a[1:]
vitri = []
for i in range(len(a)):
    if a[i] == 7:
        vitri.append(i)
if len(vitri) == 0:
    print("Not found")
else:
    print(*vitri[::-1])