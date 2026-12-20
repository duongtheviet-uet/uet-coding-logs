n, t = map(int, input().split())
ngay = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
if t < 1 or t > 12:
    print("invalid")
elif n < 1 or n > ngay[t - 1]:
    print("invalid")
else:
    s = n
    for i in range(t - 1):
        s += ngay[i]
    print(s)
