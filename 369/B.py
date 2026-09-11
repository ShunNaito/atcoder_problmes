N = int(input())

L = []
R = []

for _ in range(N):
    A, S = input().split()
    A = int(A)
    if S == "L":
        L.append(A)
    else:
        R.append(A)

ans = 0

for i in range(1, len(L)):
    ans += abs(L[i] - L[i - 1])

for i in range(1, len(R)):
    ans += abs(R[i] - R[i - 1])

print(ans)
