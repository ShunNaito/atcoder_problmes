N, M = map(int,input().split())
wall = [0 for _ in range(N + 1)]

for _ in range(M):
    L, R = map(int,input().split())
    L -= 1
    wall[L] += 1
    wall[R] -= 1
    # TLEの例
    # for i in range(L,R + 1):
    #     wall[i] += 1

wall.pop()

for i in range(N):
    if i == 0:
        continue
    wall[i] += wall[i - 1]

print(min(wall))