N = int(input())
A = list(map(int,input().split()))
seen = set()
sumL = [0] * N
sumR = [0] * N

# L
for i in range(N):
    seen.add(A[i])
    sumL[i] = len(seen)

seen.clear()

# R
for i in range(N - 1, -1, -1):
    seen.add(A[i])
    sumR[i] = len(seen)

ans = 0

for i in range(N - 1):
    ans = max(ans, sumL[i] + sumR[i + 1])

print(ans)
