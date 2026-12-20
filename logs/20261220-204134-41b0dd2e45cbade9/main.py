def max_subarray_mod(nums, m):
    tong = 0
    maxx = 0
    for i in range(len(nums)):
        s = 0
        for j in range(i, len(nums)):
            s += nums[j]
            maxx = max(maxx, s % m)
    return maxx
nums = eval(input())
m = int(input())
print(max_subarray_mod(nums, m))