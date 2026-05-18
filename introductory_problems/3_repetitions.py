s = input()
res = ln = 0
for i in range(len(s)):
    if i > 0 and s[i - 1] != s[i]:
        res = max(res, ln)
        ln = 0
    ln += 1
print(max(res, ln))
