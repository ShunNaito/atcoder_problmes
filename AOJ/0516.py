while True:
    N, K = map(int,input().split())
    if N == 0:
        break
    A = list(int(input()) for _ in range(N))
    s = [0] * (N + 1)

    for i in range(N):
        s[i + 1] = s[i] + A[i]

    result = []

    for i in range(N - K + 1):
        result.append(s[i + K] - s[i])

    print(max(result))