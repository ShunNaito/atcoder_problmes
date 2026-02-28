N, M = map(int,input().split())

chosen_number = set()

for _ in range(N):
    L = int(input())
    X = list(map(int,input().split()))
    for i in range(L):
        if X[i] not in chosen_number:
            print(X[i])
            chosen_number.add(X[i])
            break
    else:
        print(0)
