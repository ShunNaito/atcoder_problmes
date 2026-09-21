N, Q = map(int,input().split())
A = list(map(int,input().split()))
s = [0] * (N + 1)

for i in range(N):
    s[i + 1] = s[i] + A[i]

for i in range(Q):
    query = list(map(int,input().split()))
    if query[0] == 1:
        x = query[1]
        # s[x] = s[x] - A[x - 1] + A[x]
        s[x] = s[x - 1] + A[x]
        # tmp = A[x]
        # A[x] = A[x - 1]
        # A[x - 1] = tmp
        A[x - 1], A[x] = A[x], A[x - 1]
    elif query[0] == 2:
        l = query[1] - 1
        r = query[2]
        print(s[r] - s[l])
