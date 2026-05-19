n = int(input())


def f(n):
    if n in [2, 3]:
        return "NO SOLUTION"
    res = []
    for i in range(1, n + 1):
        if i % 2 == 0:
            res.append(i)
    for i in range(1, n + 1):
        if i % 2:
            res.append(i)
    return " ".join(map(str, res))


print(f(n))
