N = int(input())
D = list(map(int,input().split()))

for i in range(N - 1):
    distance = []
    for j in range(i + 1, N):
        distance.append(sum(D[i:j]))
    print(*distance)