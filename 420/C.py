N, Q = map(int,input().split())
A = list(map(int,input().split()))
B = list(map(int,input().split()))
D = []

for i in range(N):
    D.append(min(A[i], B[i]))

sum_D = sum(D)

for i in range(Q):
    c, X, V = input().split()
    X = int(X)
    V = int(V)
    if c == "A":
        A[X - 1] = V
    else:
        B[X - 1] = V
    # print(A, B, D)
    query = min(A[X - 1], B[X - 1])
    sum_D = sum_D - D[X - 1] + query
    D[X - 1] = query
    print(sum_D)


