from queue import Queue
R, C = map(int,input().split())
sy, sx = map(int,input().split())
gy, gx = map(int,input().split())

c = ["#" * (C + 1)] + ["#" + input() for _ in range(R)]
# print(c)
dist = [[-1] * (C + 1) for _ in range(R + 1)]
dist[sy][sx] = 0

direction = [(-1, 0), (1, 0), (0, -1), (0, 1)]

que = Queue()
que.put((sy, sx))

while not que.empty():
    y, x = que.get()
    for dy, dx in direction:
        y2, x2 = y + dy, x + dx
        if dist[y2][x2] != -1:
            continue
        if c[y2][x2] == "#":
            continue
        dist[y2][x2] = dist[y][x] + 1
        que.put((y2, x2))

# print(dist)
print(dist[gy][gx])
