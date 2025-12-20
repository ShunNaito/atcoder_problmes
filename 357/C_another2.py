N = int(input())

carpets = ["#"]

for k in range(1, N + 1):
    carpet = [["."] * 3 ** k for _ in range(3 ** k)]
    for x in range(3):
        for y in range(3):
            if x == 1 and y == 1:
                continue
            for i in range(3 ** (k - 1)):
                for j in range(3 ** (k - 1)):
                    carpet[x * 3 ** (k - 1) + i][y * 3 ** (k - 1) + j] = carpets[-1][i][j]
    carpets.append(carpet)

for i in range(3 ** N):
    print(*carpets[-1][i], sep="")
                