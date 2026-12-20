s = input()
a = list(s)
kq = s
for i in range(len(a)):
    for j in range(i + 1, len(a)):
        a[i], a[j] = a[j], a[i]
        t = ''.join(a)

        if t < kq:
            kq = t
        a[i], a[j] = a[j], a[i]
print(kq)
