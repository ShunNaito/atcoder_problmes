import copy
N = int(input())

S1 = [list(input()) for _ in range(N)]
T = [list(input()) for _ in range(N)]
# S2 = [["."] * N for _ in range(N)]
# print(S2)
max_counter = N * N


def rotate(S1):
    S2 = copy.deepcopy(S1)
    # print(S2)
    for i in range(N):
        for j in range(N):
            # print(i, j)
            # print(N - 1)
            S2[j][(N - 1) - i] = S1[i][j]
    return S2

# print(S2)
def count_match(S, T):
    counter = 0
    for i in range(N):
        for j in range(N):
            if S[i][j] == T[i][j]:
                counter += 1
    return counter

S1_N = count_match(S1, T)
S1 = rotate(S1)
# print(S1)
S1_E = count_match(S1, T) - 1
S1 = rotate(S1)
S1_S = count_match(S1, T) - 2
S1 = rotate(S1)
S1_W = count_match(S1, T) - 3

ans = max_counter - max(S1_N, S1_E, S1_S, S1_W)

print(ans)


