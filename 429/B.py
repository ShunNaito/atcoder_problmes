N, M = map(int,input().split())
A = list(map(int,input().split()))
total_A = sum(A)

for i in range(N):
    if total_A - A[i] == M:
        print("Yes")
        break
else:
    print("No")
