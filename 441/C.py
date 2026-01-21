N, K, X = map(int,input().split())
A = list(map(int,input().split()))

# min_sake = sum(A[:K])
A.sort(reverse=True)
min_sake = sum(A[N - K:])


if min_sake < X:
    print(-1)
else:
    sake = 0
    for i in range(N - K, N):
        sake += A[i]
        if sake >= X:
            print(i + 1)
            break
