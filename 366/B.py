N = int(input())
S = []
M = 0

for _ in range(N):
    S_string = input()
    S.append(S_string)
    M = max(M, len(S_string))

T = [[""] * N for _ in range(M)]

for i in range(N):
    for j in range(len(S[i])):
        T[j][N - 1 - i] = S[i][j]
        # print(i, j)
        # print(S[i][j], T)

# for i in range(M):
#     for j in range(N - 1, -1, -1):
#         if T[i][j]


for i in range(M):
    T_i_len = len("".join(T[i]))
    count = 0
    for j in range(N):
        if not T[i][j]:
            print("*", end="")
        else:
            print(T[i][j], end="")
            count += 1
        if count == T_i_len:
            break
    print()
