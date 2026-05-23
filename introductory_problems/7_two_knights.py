n = int(input())


def f(k):
    total = (k * k) * (k * k - 1) // 2
    cnt = (k - 2) * (k - 1)
    return total - cnt * 4


for i in range(1, n + 1):
    print(f(i))
