t = int(input())
for _ in range(t):
    a, b = list(map(int, input().split()))
    print("YES" if (a + b) % 3 == 0 and a <= b * 2 and b <= a * 2 else "NO")
