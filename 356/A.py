N, L, R = map(int,input().split())
L -= 1

A = [i for i in range(1, N + 1)]

ans = A[:L] + A[L:R][::-1] + A[R:]

print(*ans)