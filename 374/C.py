N = int(input())

K = list(map(int,input().split()))

min_diff = 10 ** 8

for i in range(2 ** N):
    A = []
    B = []
    for j in range(N):
        if ((i >> j) & 1):
            A.append(K[j])
        else:
            B.append(K[j])
    total_A = sum(A)
    total_B = sum(B)
    diff = abs(total_A - total_B)
    if diff < min_diff:
        ans = max(total_A, total_B)
        min_diff = diff

print(ans)
    