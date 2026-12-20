a = list(map(int, input().split()))
b = []
for x in a:
    if len(b) == 0 or x > b[-1]:
        b.append(x)
    else:
        for i in range(len(b)):
            if b[i] >= x:
                b[i] = x
                break
print(len(b))
