s = input()
freq = {}
for c in s:
    freq[c] = freq.get(c, 0) + 1
cnt = 0
ele = ""
left = []
right = []

for k, v in freq.items():
    if v % 2:
        cnt += 1
        ele = k
    for _ in range(v // 2):
        left.append(k)
        right.append(k)
    if cnt > 1:
        break
if cnt > 1:
    print("NO SOLUTION")
else:
    print("".join(left) + ele + "".join(right[::-1]))
