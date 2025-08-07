N, K, X = map(int,input().split())
S = []
for _ in range(N):
    S.append(input())

ans = []

if K == 1:
    for i in range(N):
        ans.append(S[i])
elif K == 2:
    for i in range(N):
        for j in range(N):
            ans.append(S[i] + S[j])
elif K == 3:
    for i in range(N):
        for j in range(N):
            for k in range(N):
                ans.append(S[i] + S[j] + S[k])
elif K == 4:
    for i in range(N):
        for j in range(N):
            for k in range(N):
                for l in range(N):
                    ans.append(S[i] + S[j] + S[k] + S[l])
elif K == 5:
    for i in range(N):
        for j in range(N):
            for k in range(N):
                for l in range(N):
                    for m in range(N):
                        ans.append(S[i] + S[j] + S[k] + S[l] + S[m])

ans.sort()
# print(ans)

print(ans[X - 1])