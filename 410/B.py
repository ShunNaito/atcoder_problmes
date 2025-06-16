N, Q = map(int,input().split())
X = list(map(int,input().split()))
B = [0] * N
ans = []

for i in range(Q):
    if X[i] >= 1:
        B[X[i]-1] += 1
        ans.append(X[i])
    elif X[i] == 0:
        insert_index = B.index(min(B))
        B[insert_index] += 1
        ans.append(insert_index + 1)

print(*ans)
