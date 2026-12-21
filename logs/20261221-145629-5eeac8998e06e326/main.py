a = float(input())
b = float(input())
c = float(input())
if a == 0:
    if b == 0:
        if c == 0:
            print("Vo so nghiem")
        else:
            print("Vo nghiem")
    else:
        x = -c / b
        print("Nghiem x = %.2f" % x)
else:
    d = b*b - 4*a*c
    if d < 0:
        print("Vo nghiem")
    elif d == 0:
        x = -b / (2*a)
        print("Nghiem kep x = %.2f" % x)
    else:
        x1 = (-b - d**0.5) / (2*a)
        x2 = (-b + d**0.5) / (2*a)
        if x1 > x2:
            x1, x2 = x2, x1
        print("Nghiem x1 = %.2f, x2 = %.2f" % (x1, x2))
