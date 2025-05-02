N = int(input())
W = []
X = []
ans = 0

for _ in range(N):
    W_i, X_i = map(int,input().split())
    W.append(W_i)
    X.append(X_i)

for _ in range(24):
    participants = 0
    for i in range(N):
        X[i] = (X[i] + 1) % 24
        if 9 <= X[i] <= 17:
            participants += W[i]        
    ans = max(ans, participants)

print(ans)
