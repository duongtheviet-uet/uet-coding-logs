n = int(input())
t = int(input())
if t < 1 or t > 12:
    print("invalid")
else:
    ngay = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if n < 1 or n > ngay[t - 1]:
        print("invalid")
    else:
        tong = n
        for i in range(t - 1):
            tong += ngay[i]
        print(tong)
