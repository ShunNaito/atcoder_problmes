from queue import Queue
N, M, L, S, T = map(int,input().split())
G = [[] for _ in range(N)]

for _ in range(M):
    U, V, C = map(int,input().split())
    G[U - 1].append((V - 1, C))

# ans = []
ans = set()

# for i in range(N):
    # dist = [-1] * N
    # dist[i] = 0
que = Queue()
que.put((0, 0, 0))

while not que.empty():
    # print(que.get())
    v, count, cost = que.get()
    # print(v, count, cost)
    if count < L:
        for next_v in G[v]:
            que.put((next_v[0], count + 1, cost + next_v[1]))
    else:
        if S <= cost <= T:
            ans.add(v + 1)

ans = list(ans)
ans.sort()
print(*ans)

            
    

