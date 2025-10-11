from queue import Queue
N, M = map(int,input().split())
dependence = [0] * N
G = [[] for _ in range(N)]

for _ in range(M):
    F, S = map(int,input().split())
    G[F].append(S)
    dependence[S] += 1

que = Queue()

for index, value in enumerate(dependence):
    if value == 0: que.put(index)

while not que.empty():
    v = que.get()
    for next_v in G[v]:
        dependence[next_v] -= 1
        if dependence[next_v] == 0: que.put(next_v)

for i in range(N):
    if dependence[i] != 0:
        print("No")
        break
else:
    print("Yes")
