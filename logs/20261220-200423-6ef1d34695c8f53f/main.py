s = input().strip()
k = int(input())
stack = []
xoa = len(s) - k
for c in s:
    while stack and xoa > 0 and stack[-1] < c:
        stack.pop()
        xoa -= 1
    stack.append(c)
print(''.join(stack[:k]))