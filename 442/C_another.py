N, M = map(int,input().split())

reseatchers = [[] for _ in range(N)]

for _ in range(M):
    A, B = map(int,input().split())
    reseatchers[A - 1].append(B - 1)
    reseatchers[B - 1].append(A - 1)

for i in range(N):
    n = N - len(reseatchers[i]) - 1
    ans = n * (n - 1) * (n - 2) // 6
    print(ans)



