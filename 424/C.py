from queue import Queue
N = int(input())

dist = [-1] * (N + 1)
G = [set() for _ in range(N + 1)]

que = Queue()

for i in range(1, N + 1):
    A, B = map(int,input().split())
    if A == 0 and B == 0:
        que.put(i)
        dist[i] = 0
    else:
        G[A].add(i)
        G[B].add(i)

while not que.empty():
    v = que.get()
    for next_v in G[v]:
        if dist[next_v] != -1:
            continue
        que.put(next_v)
        dist[next_v] = dist[v] + 1

ans = 0

for i in range(1, N + 1):
    if dist[i] != -1:
        ans += 1

print(ans)