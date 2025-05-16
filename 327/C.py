A = [list(map(int,input().split())) for _ in range(9)]
success = True
total = 45

for i in A:
    if sum(set(i)) != total:
        print("No")
        exit()

A_transposed = list(zip(*A))

for i in A_transposed:
    if sum(set(i)) != total:
        print("No")
        exit()

A_three = []

for i in range(0, 9, 3):
    A_three.append(A[i][0:3] + A[i+1][0:3] + A[i+2][0:3])
    A_three.append(A[i][3:6] + A[i+1][3:6] + A[i+2][3:6])
    A_three.append(A[i][6:9] + A[i+1][6:9] + A[i+2][6:9])

for i in A_three:
    if sum(set(i)) != total:
        print("No")
        exit()

print("Yes")