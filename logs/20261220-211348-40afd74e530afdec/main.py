a = list(map(int, input().split()))
n = len(a)
dp = [1] * n
truoc = [-1] * n
for i in range(n):
    for j in range(i):
        if a[j] < a[i] and dp[j] + 1 > dp[i]:
            dp[i] = dp[j] + 1
            truoc[i] = j
k = dp.index(max(dp))
b = []
while k != -1:
    b.append(a[k])
      k = truoc[k]
b.reverse()
print(*b)
