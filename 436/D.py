from collections import defaultdict
from collections import deque

H, W = map(int,input().split())
S = list(list(input()) for _ in range(H))

directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]
dist = [[-1] * W for _ in range(H)]
dist[0][0] = 0
que = deque()
que.append((0, 0))

warp = defaultdict(list)

for i in range(H):
    for j in range(W):
        if S[i][j] != "." and S[i][j] != "#":
            warp[S[i][j]].append((i, j))

while que:
    x, y = que.popleft()
    current = S[x][y]

    if current != ".":
        for i, j in warp[current]:
            if (i != x or j != y) and dist[i][j] == -1:
                dist[i][j] = dist[x][y] + 1
                que.append((i, j))
        warp[current] = []
                
    for dx, dy in directions:
        x2, y2 = x + dx , y + dy
        if x2 < 0 or x2 >= H or y2 < 0 or y2 >= W or S[x2][y2] == "#":
            continue
        if dist[x2][y2] != -1:
            continue
        dist[x2][y2] = dist[x][y] + 1
        que.append((x2, y2))

print(dist[H - 1][W - 1])
