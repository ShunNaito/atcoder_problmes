X = int(input())
grid = [[i * j for j in range(1, 10)] for i in range(1, 10)]
ans = 0

for i in range(9):
    for j in range(9):
        if grid[i][j] != X:
            ans += grid[i][j]

print(ans)