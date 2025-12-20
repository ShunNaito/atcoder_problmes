N = int(input())
K = ["#"]

for i in range(1, N + 1):
    S = []
    grid = []
    for j in range(9):
        if j != 4:
            grid.append(K[i - 1])
        else:
            if i == 1:
                grid.append(".")
            else:
                grid.append([["."] * (3 ** (i - 1)) for _ in range(3 ** (i - 1))])
    
    carpet = [["."] * (3 ** i) for _ in range(3 ** i)]

    if i == 1:
        for j in range(3 ** i * 3 ** i):
            quotient = j // 3
            reminder = j % 3
            carpet[quotient][reminder] = grid[j]
    else:
        for j in range(9):
            quotient = j // 3
            reminder = j % 3
            for k in range(3 ** (i - 1)):
                for l in range(3 ** (i - 1)):
                    carpet[3 ** (i - 1) * quotient + k][3 ** (i - 1) * reminder + l] = grid[j][k][l]

    K.append(carpet)

for i in range(3 ** N):
    for j in range(3 ** N):
            print(K[-1][i][j], end="")
    print()


