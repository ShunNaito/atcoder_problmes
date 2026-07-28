N, K = map(int,input().split())

A = [0] * (N + 1)

if K > N:
    print(1)
    exit()

for i in range(K):
    A[i] = 1

S = [0] * (N + 1)

for i in range(K):
    S[i + 1] = (S[i] + A[i])

for right in range(K, N):
    A[right] = S[right] - S[right - K]
    S[right + 1] = (S[right] + A[right]) % (10 ** 9)

A[N] = (S[N] - S[N - K]) % (10 ** 9) 

print(A[N])