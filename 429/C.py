N = int(input())
A = list(map(int,input().split()))
# combinations = []
# triple = set()
ans = 0

for i in range(N):
    for j in range(i + 1, N):
        for k in range(j + 1, N):
            triple = {A[i], A[j], A[k]}
            # print(triple)
            # print(i, j, k)
            if len(triple) == 2:
                ans += 1

print(ans)
            
            

