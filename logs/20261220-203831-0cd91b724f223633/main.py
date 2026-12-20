def count_smaller(nums):
    kq = []
    for i in range(len(nums)):
        dem = 0
        for j in range(i + 1, len(nums)):
            if nums[j] < nums[i]:
                dem += 1
        kq.append(dem)
    return kq
nums = list(map(int, input().split()))
print(count_smaller(nums))