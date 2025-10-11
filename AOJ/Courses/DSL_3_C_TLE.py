N, Q = map(int,input().split())
a = list(map(int,input().split()))
x = list(map(int,input().split()))

for i in range(Q):
    counter = 0
    for j in range(N):
        total = 0
        for k in range(j, N):
            if total + a[k] <= x[i]:
                total += a[k]
                counter += 1
            else:
                break
    print(counter)