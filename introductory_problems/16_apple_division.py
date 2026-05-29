n = int(input())
nums = list(map(int, input().split()))

total = sum(nums)

def f(i, sum_yet):
    if i >= len(nums):
        return abs(total - 2 * sum_yet)
    skip=f(i + 1, sum_yet)
    take=f(i + 1, sum_yet + nums[i])
    return min(skip,take)


print(f(0, 0))
