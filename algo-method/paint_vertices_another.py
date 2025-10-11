N, M = map(int,input().split())
G = [[] for _ in range(N)]
dist = [-1] * N

for _ in range(M):
    A, B = map(int,input().split())
    G[A].append(B)
    G[B].append(A)

dist[0] = 0
nodes = [[] for _ in range(N)]
nodes[0] = [0]

for k in range(1, N):
    for v in nodes[k - 1]:
        for next_v in G[v]:
            if dist[next_v] != -1:
                continue
            # dist[next_v] = dist[v] + 1
            dist[next_v] = k
            nodes[k].append(next_v)

for i in range(N):
    nodes[i].sort()
    print(*nodes[i])
