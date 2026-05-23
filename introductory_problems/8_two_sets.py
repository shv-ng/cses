n = int(input())

sm = n * (n + 1) // 2
if sm % 2:
    print("NO")
else:
    print("YES")
    s = set()
    need = sm // 2
    for i in range(n, 0, -1):
        if i <= need:
            need -= i
            s.add(i)
    print(len(s))
    print(" ".join(map(str, s)))
    print(n - len(s))
    print(" ".join(map(str, [i for i in range(1, n + 1) if i not in s])))
