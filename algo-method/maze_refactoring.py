from queue import Queue

H, W = map(int,input().split())
X0, Y0, X1, Y1 = map(int,input().split())
S = list(list(input()) for _ in range(H))
dist = [[-1] * W for _ in range(H)]
directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]
dist[X0][Y0] = 0

que = Queue()
que.put((X0, Y0))

while not que.empty():
    x, y = que.get()
    for dx, dy in directions:
        x2, y2 = x + dx , y + dy
        if x2 < 0 or x2 >= H or y2 < 0 or y2 >= W or S[x2][y2] == "B":
            continue
        if dist[x2][y2] != -1:
            continue
        dist[x2][y2] = dist[x][y] + 1
        que.put((x2, y2))

print(dist[X1][Y1])
