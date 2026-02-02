N, T = map(int,input().split())
A = list(map(int,input().split()))

ans = T
resumption_time = 0

for i in range(N):
    if A[i] > resumption_time:
        if A[i] + 100 > T:
            add_time = T - A[i]
        else:
            add_time = 100
        resumption_time = A[i] + add_time
        ans -= add_time

print(ans)
    

