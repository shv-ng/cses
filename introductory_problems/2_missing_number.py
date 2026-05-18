n = int(input())
nums = map(int, input().split())
total = n * (n + 1) // 2
print(total - sum(nums))
