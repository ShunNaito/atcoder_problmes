N = int(input())
A = list(map(int,input().split()))

A_distance = [0] * N
A_distance[1] = A[1]

for i in range(2, N):
    way1 = A_distance[i - 1] + A[i]
    way2 = A_distance[i - 2] + (A[i] * 2)
    A_distance[i] = min(way1, way2)

print(A_distance[N - 1])
