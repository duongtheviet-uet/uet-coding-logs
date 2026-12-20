s = input()
a = []
for x in s:
    if x == '(' or x == '[' or x == '{':
        a.append(x)
    else:
        if len(a) == 0:
            print("NO")
            exit()
        y = a.pop()
        if (x == ')' and y != '(') or (x == ']' and y != '[') or (x == '}' and y != '{'):
            print("NO")
            exit()
if len(a) == 0:
    print("YES")
else:
    print("NO")


