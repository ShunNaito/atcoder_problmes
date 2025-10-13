from queue import Queue
from collections import deque
N, X, Y = map(int,input().split())
X -= 1
Y -= 1

G = [[] for _ in range(N)]

for _ in range(N - 1):
    u, v = map(int,input().split())
    u, v = u - 1, v - 1
    G[u].append(v)
    G[v].append(u)

T = [-1] * N
T [X] = -2

que = Queue()
que.put(X)

while not que.empty():
    vertex = que.get()
    for next_vertex in G[vertex]:
        if T[next_vertex] != -1:
            continue
        que.put(next_vertex)
        T[next_vertex] = vertex

current = Y
ans = deque()
while current != X:
    ans.appendleft(current + 1)
    current = T[current]

ans.appendleft(X + 1)

print(*ans)

