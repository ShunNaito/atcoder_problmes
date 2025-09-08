def check(i, j):
    if i < 0 or i >= H or j < 0 or j >= W:
        return 0
    else:
        if grid[i][j] == "#":
            return 1
        else:
            return 0

H, W = map(int,input().split())

grid = [list(input()) for _ in range(H)]

# print(grid)

for i in range(H):
    for j in range(W):
        if grid[i][j] == "#":
            counter = 0
            counter += check(i - 1, j)
            counter += check(i + 1, j)
            counter += check(i, j - 1)
            counter += check(i, j + 1)
            # print(counter)
            if counter != 2 and counter != 4:
                print("No")
                exit()

print("Yes")

        
