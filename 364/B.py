H, W = map(int,input().split())
S_i, S_j = map(int,input().split())

C = list(list(input()) for _ in range(H))

X = input()

for char in X:
    y = 0
    x = 0
    match char:
        case "U":
            y = -1
        case "L":
            x = -1
        case "D":
            y = 1
        case "R":
            x = 1
    S_i += y
    S_j += x
    if S_i < 1 or S_i > H or S_j < 1 or S_j > W or C[S_i - 1][S_j - 1] == "#":
        S_i -= y
        S_j -= x

print(S_i, S_j)
