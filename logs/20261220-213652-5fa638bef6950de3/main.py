nums = eval(input())
a = []
for i in range(len(nums)):
    dem = 0
    for j in range(i + 1, len(nums)):
        if nums[j] < nums[i]:
            dem += 1
    a.append(dem)
print(a)

