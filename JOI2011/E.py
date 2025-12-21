from queue import Queue
H, W, N = map(int,input().split())

grid = [list(input()) for _ in range(H)]
goal = [()] * N

for i in range(H):
    for j in range(W):
        if grid[i][j] == "S":
            sy, sx = i, j
        elif grid[i][j] == "." or grid[i][j] == "X":
            continue
        else:
            # print(int(grid[i][j]))
            goal[int(grid[i][j]) - 1] = (i, j)

# print(goal)

ans = 0
direction = [(-1, 0), (1, 0), (0, -1), (0, 1)]
que = Queue()

for i in range(N):
    dist = [[-1] * W for _ in range(H)]

    que.put((sy, sx))
    dist[sy][sx] = 0

    while not que.empty():
        y, x = que.get()
        for dy, dx in direction:
            y2, x2 = y + dy, x + dx
            if y2 < 0 or y2 >= H or x2 < 0 or x2 >= W or grid[y2][x2] == "X":
                continue
            if dist[y2][x2] != -1:
                continue
            que.put((y2, x2))
            dist[y2][x2] = dist[y][x] + 1
    
    gy, gx = goal[i]
    ans += dist[gy][gx]
    sy, sx = gy, gx

print(ans)
