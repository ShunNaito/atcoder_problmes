N, M = map(int,input().split())
D = list(map(int,input().split()))

distance = [False] * (N + 1)
distance[0] = True

for i in range(M):
    for j in range(D[i], N + 1):
        if distance[j - D[i]] == True:
            distance[j] = True

if distance[N]:
    print("Yes")
else:
    print("No")