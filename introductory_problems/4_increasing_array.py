n = len(input())
nums = list(map(int, input().split()))
res = 0
for i in range(1, len(nums)):
    res += max(0, nums[i - 1] - nums[i])
    nums[i] = max(nums[i - 1], nums[i])
print(res)
