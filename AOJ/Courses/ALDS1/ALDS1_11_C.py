from queue import Queue
n = int(input())

G = [[] for _ in range(n)]

for _ in range(n):
    u, k, *v = map(int,input().split())
    for i in range(len(v)):
        G[u - 1].append(v[i] - 1)

que = Queue()
que.put(0)

dist = [-1] * n
dist[0] = 0

while not que.empty():
    u_num = que.get()
    for v_num in G[u_num]:
        if dist[v_num] != -1:
            continue
        dist[v_num] = dist[u_num] + 1
        que.put(v_num)

for index, value in enumerate(dist):
    print(index + 1, value)
