S = input()

S = S.split("|")
S.pop(0)
S.pop()

A = []

for i in range(len(S)):
    A.append(len(S[i]))

print(*A)