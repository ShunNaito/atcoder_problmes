from collections import defaultdict
N, M = map(int,input().split())

dishes_count = []
ingredients_dishes = defaultdict(list)

for i in range(M):
    K, *A = list(map(int,input().split()))
    dishes_count.append(K)
    for j in range(K):
        ingredients_dishes[A[j]].append(i)

B = list(map(int,input().split()))

ans = 0

for i in range(N):
    for dish in ingredients_dishes[B[i]]:
        dishes_count[dish] -= 1
        if dishes_count[dish] == 0:
            ans += 1
    print(ans)
