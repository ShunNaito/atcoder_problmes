N, A = map(int,input().split())
T = list(map(int,input().split()))

time = 0

for i in range(N):
    time = max(T[i], time)
    time += A
    print(time)
