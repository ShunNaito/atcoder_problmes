from queue import Queue

N, M = map(int,input().split())
G = [[] for _ in range(N)]
dist = [-1] * N
# print(dist)

for _ in range(M):
    A, B = map(int,input().split())
    G[A].append(B)
    G[B].append(A)

# print(G)

dist[0] = 0
nodes = [[] for _ in range(N)]
nodes[0] = [0]
que = Queue()

que.put(0)

while not que.empty():
    v = que.get()
    for next_v in G[v]:
        if dist[next_v] != -1:
            continue
        dist[next_v] = dist[v] + 1
        nodes[dist[v] + 1].append(next_v)
        que.put(next_v)

# print(nodes)

for i in range(N):
    nodes[i].sort()
    print(*nodes[i])

print(nodes)
# for i in range(N):
#     ans = []
#     for j, v in enumerate(dist):
#         if i == v:
#             ans.append(j)
#     print(*ans)
