n = int(input())
a = []
for i in range(n):
    ten = input()
    a.append(ten)
for i in range(n):
    if a[i] == "Nemo":
        truoc = a[(i - 1) % n]
        sau = a[(i + 1) % n]
        print(truoc, "and", sau)
        break