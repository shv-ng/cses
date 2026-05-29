s = input()
res = set()
n = len(s)


def f(mask, path: list[str]):
    if mask == (1 << n) - 1:
        res.add("".join(path[:]))
        return

    for i in range(n):
        if mask & 1 << i:
            continue
        path.append(s[i])
        f(mask | 1 << i, path)
        path.pop()


f(0, [])
print(len(res))
print("\n".join(sorted(res)))
