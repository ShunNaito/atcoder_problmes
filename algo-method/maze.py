from queue import Queue

H, W = map(int,input().split())
X0, Y0, X1, Y1 = map(int,input().split())
S = list(list(input()) for _ in range(H))
dist = [[-1] * W for _ in range(H)]
directions = ((1, 0), (-1, 0), (0, -1), (0, 1))
# dist = [[-1] * W] * H
# print(dist)
dist[X0][Y0] = 0
# print(dist)

que = Queue()
que.put([X0, Y0])

while not que.empty():
    v = que.get()
    for move in directions:
        next_v = (v[0] + move[0] , v[1] + move[1])
        # print(next_v)
        if next_v[0] < 0 or next_v[0] >= H or next_v[1] < 0 or next_v[1] >= W:
            continue
        elif S[next_v[0]][next_v[1]] == "B" or dist[next_v[0]][next_v[1]] != -1:
            continue
        else:
            dist[next_v[0]][next_v[1]] = dist[v[0]][v[1]] + 1
            que.put(next_v)

# print(dist)
print(dist[X1][Y1])



