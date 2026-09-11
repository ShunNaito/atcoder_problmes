N = int(input())
A = list(map(int,input().split()))

ans = 0

for i in range(1, N + 1):
    for j in range(2 * N - 2):
        if A[j] == i:
            if A[j + 2] == i:
                ans += 1
            break

print(ans)