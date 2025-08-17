N, M = map(int,input().split())
S = input()
T = input()

# ans = [True] * N
operated_S = [0 for _ in range(N + 1)]

for _ in range(M):
    L, R = map(int,input().split())
    L -= 1
    operated_S[L] += 1
    operated_S[R] -= 1

# operated_S.pop()

for i in range(N):
    if i == 0:
        continue
    operated_S[i] += operated_S[i - 1]

# print(operated_S)
ans = []

for i in range(N):
    if operated_S[i] % 2 == 0:
        ans.append(S[i])
    else:
        ans.append(T[i])

print("".join(ans))

