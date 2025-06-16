N, Q = map(int,input().split())
A = [i for i in range(1, N + 1)]
k = 0

for i in range(Q):
    query = list(map(int,input().split()))
    match query[0]:
        case 1:
            A[(query[1] - 1 + k) % N] = query[2]
        case 2:
            print(A[(query[1] - 1 + k) % N])
        case 3:
            k += query[1]
        


    




