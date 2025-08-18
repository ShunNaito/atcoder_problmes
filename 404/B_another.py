import copy
N = int(input())

S1 = [list(input()) for _ in range(N)]
T = [list(input()) for _ in range(N)]
max_counter = N * N


def rotate(S1):
    S2 = copy.deepcopy(S1)
    for i in range(N):
        for j in range(N):
            S2[j][(N - 1) - i] = S1[i][j]
    return S2

def count_diff(S, T):
    counter = 0
    for i in range(N):
        for j in range(N):
            if S[i][j] != T[i][j]:
                counter += 1
    return counter

ans = 100 * 100 + 1
for i in range(4):
    ans = min(ans, count_diff(S1, T) + i)
    S1 = rotate(S1)
    
print(ans)


