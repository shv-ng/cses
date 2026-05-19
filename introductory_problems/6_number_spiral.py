t = int(input())
for _ in range(t):
    y, x = list(map(int, input().split()))
    ans = 0
    if x > y:
        if x % 2:
            ans = x * x - y + 1
        else:
            ans = (x - 1) * (x - 1) + y
    else:
        if y % 2 == 0:
            ans = y * y - x + 1
        else:
            ans = (y - 1) * (y - 1) + x
    print(ans)
