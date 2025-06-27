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
