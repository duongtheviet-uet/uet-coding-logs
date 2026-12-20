a = input()
b = input()
c = input()
d = input()
ds = [a, b, c, d]
ds.sort()
for x in ds:
    if x == a:
        print("A", end="")
    elif x == b:
        print("B", end="")
    elif x == c:
        print("C", end="")
    else:
        print("D", end="")
      