N, M = map(int,input().split())
A = list(map(int,input().split()))
X = []

for i in range(1, N + 1):
    if i not in A:
        X.append(i)

print(len(X))
print(*X)
