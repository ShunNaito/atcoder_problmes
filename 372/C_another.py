N, Q = map(int,input().split())
S = list(input())
ans = 0

for i in range(len(S) - 2):
    if S[i] == "A" and S[i + 1] == "B" and S[i + 2] == "C":
        ans += 1

for _ in range(Q):
    X, C = input().split()
    X = int(X) - 1
    for i in range(3):
        index = X - i
        if 0 <= index and index + 2 < N:
            if S[index] == "A" and S[index + 1] == "B" and S[index + 2] == "C":
                ans -= 1
    S[X] = C
    for i in range(3):
        index = X - i
        if 0 <= index and index + 2 < N:
            if S[index] == "A" and S[index + 1] == "B" and S[index + 2] == "C":
                ans += 1

    print(ans)