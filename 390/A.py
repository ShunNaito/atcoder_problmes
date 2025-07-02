A = list(map(int,input().split()))
count = 0

for i in range(len(A) - 1):
    if A[i + 1] < A[i]:
        A[i + 1], A[i] = A[i], A[i + 1]
        # tmp = A[i + 1]
        # A[i + 1] = A[i]
        # A[i] = tmp
        count += 1

if count == 1:
    print("Yes")
else:
    print("No")