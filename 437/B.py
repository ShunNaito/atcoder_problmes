H, W, N = map(int,input().split())
A = [list(map(int,input().split())) for _ in range(H)]
B = set()

for _ in range(N):
    B.add(int(input()))

ans = 0

for i in range(H):
    count = 0
    for j in range(W):
        if A[i][j] in B:
            count += 1
    ans = max(ans, count)

print(ans)

