n = int(input())


def create(n):
    if n == 1:
        return ["0", "1"]
    code = []
    prev = create(n - 1)
    for v in prev:
        code.append("0" + v)
    for v in prev[::-1]:
        code.append("1" + v)
    return code


print("\n".join(create(n)))
