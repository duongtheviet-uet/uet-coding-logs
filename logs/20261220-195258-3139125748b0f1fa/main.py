def longest_increasing(nums):
    n = len(nums)
    dp = [1] * n
    for i in range(n):
        for j in range(i):
            if nums[i] > nums[j]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)
nums = list(map(int, input().replace(",", " ").replace("[", "").replace("]", "").split()))
print(longest_increasing(nums))