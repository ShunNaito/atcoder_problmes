import copy
H, W, D = map(int,input().split())

S = list(list(input()) for _ in range(H))

ans = 0

# H + W = D
# (1, 0), (-1, 0), (0, 1), (0, -1)

for i in range(H):
    for j in range(W):
        if S[i][j] == "#":
            continue
        Sij = copy.deepcopy(S)

        Sij[i][j] = "#"
        humidified_cells = 1

        for h in range(-D, D + 1):
            for w in range(- (D - abs(h)), (D - abs(h)) + 1):
                if i + h < 0 or i + h >= H:
                    continue
                if j + w < 0 or j + w >= W:
                    continue
                if Sij[i + h][j + w] == ".":
                    humidified_cells += 1
                    Sij[i + h][j + w] = "#"

        for k in range(H):
            for l in range(W):
                if S[k][l] == "#":
                    continue        
                add = 0
                for h in range(-D, D + 1):
                    for w in range(- (D - abs(h)), (D - abs(h)) + 1):
                        if k + h < 0 or k + h >= H:
                            continue
                        if l + w < 0 or l + w >= W:
                            continue
                        if Sij[k + h][l + w] == ".":
                            add += 1
                
                # print(humidified_cells, add)

                ans = max(ans, humidified_cells + add)

print(ans)