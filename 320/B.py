S = input()
ans = 0

for i in range(len(S)):
    for j in range(i + 1, len(S) + 1):
        substring = S[i:j]
        if substring == substring[::-1]:
            if len(substring) > ans:
                ans = len(substring)

print(ans)
