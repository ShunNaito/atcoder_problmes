S = input()
ans = []

for i in range(len(S)):
    if S[i].isupper():
        ans.append(S[i])

print("".join(ans))