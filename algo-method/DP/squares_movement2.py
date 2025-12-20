N, M = map(int,input().split())
A = list(map(int,input().split()))

A_distance = [0] * N
A_distance[1] = A[1]

for i in range(2, N):
    way = []
    for j in range(1, min(i + 1, M + 1)):
        way.append(A_distance[i - j] + A[i] * j)
    A_distance[i] = min(way)

print(A_distance[N - 1])
