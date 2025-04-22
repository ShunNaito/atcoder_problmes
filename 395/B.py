N = int(input())
grid = [["?" for _ in range(N)] for _ in range(N)]

for i in range(N):
    i = i + 1
    j = N + 1 - i
    if i <= j:
        for row_num in range(i - 1, j):
            for column_num in range(i - 1, j):
                if i % 2 == 1:
                    grid[row_num][column_num] = "#"
                else:
                    grid[row_num][column_num] = "."

for i in grid:
    print(*i, sep='')