n = int(input())


def solve(n, source, target, helper):
    if n == 0:
        return
    solve(n - 1, source, helper, target)
    print(source, target)
    solve(n - 1, helper, target, source)


print(pow(2, n) - 1)
solve(n, 1, 3, 2)
