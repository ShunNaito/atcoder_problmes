N = int(input())
A = list(map(int,input().split()))
counter = 1

for i in range(N):
    if i == 0:
        continue

    if A[i] == A[i-1]:
        counter += 1
    else:
        counter = 1

    if counter >= 3:
        print("Yes")
        break
else:
    print("No")
