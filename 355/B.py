N, M = map(int,input().split())
A = list(map(int,input().split()))
B = list(map(int,input().split()))

C = A + B

C.sort()

count = 0

for i in range(N + M):
    if C[i] in A:
        count += 1
    else:
        count = 0
    if count >= 2:
        print("Yes")
        break
else:
    print("No")
