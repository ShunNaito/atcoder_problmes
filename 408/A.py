N, S = map(int,input().split())
T = list(map(int,input().split()))

start_time = 0

for i in range(N):
    awaking_time = T[i] - start_time
    if awaking_time >= S + 0.5:
        print("No")
        break
    start_time = T[i]
else:
    print("Yes")