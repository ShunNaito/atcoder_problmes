N = int(input())
A = list(map(int,input().split()))

for i in range(N):
    if i == 0:
        print("-1")
        continue
    for j in range(i - 1, -1, -1):
        if A[j] > A[i]:
            print(j + 1)
            break
    else:
        print("-1")