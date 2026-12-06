def is_isomorphic(a: str, b: str) -> bool:
    d1 = {}
    d2 = {}
    for i in range(len(a)):
        if a[i] in d1 and d1[a[i]] != b[i]:
            return False
        if b[i] in d2 and d2[b[i]] != a[i]:
            return False
        d1[a[i]] = b[i]
        d2[b[i]] = a[i]
    return True
a, b = input().split()
print(is_isomorphic(a, b))