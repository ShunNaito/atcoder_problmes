import copy
N, M = map(int,input().split())

S = list(list(input()) for _ in range(N))
T = list(list(input()) for _ in range(M))

def check(S, T):
    for i in range(M):
        for j in range(M):
            if S[i][j] != T[i][j]:
                return False
    else:
        return True

for i in range(N - M + 1):
    for j in range(N - M + 1):
        S_part = copy.deepcopy(T)
        for k in range(i, i+M):
            for l in range(j, j+M):
                S_part[k - i][l - j] = S[k][l]
        if check(S_part, T):
            print(i + 1, j + 1)