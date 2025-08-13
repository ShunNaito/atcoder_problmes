import itertools
import bisect
N, Q = map(int,input().split())
A = list(map(int,input().split()))
# B = list(int(input()) for _ in range(Q))
# sum_A = sum(A)
# max_A = max(A)
# s = [0] * (max_A + 1)
# s = [0] * (N + 1)
# c = [0] * (max_A + 1)
A.sort()

# for i in range(N):
    # s[A[i]] += A[i]
    # c[A[i]] += 1
    
s = [0] + list(itertools.accumulate(A))
# s = list(itertools.accumulate(s))

# print(A)
# print(s)
# c = list(itertools.accumulate(c))
# for i in range(len(s) - 1):
#     s[i + 1] += s[i]
#     c[i + 1] += c[i]

# print(s, c)

# for i in range(1, max_A + 1):
#     for j in range(N):
#         if A[j] < i:
#             s[i] += A[j]
#             c[i] += 1
# print(s, c)

for j in range(Q):
    # x = 0
    # for i in range(N):
    #     x += min(A[i], B[j] - 1)
    b = int(input())
    c = bisect.bisect_right(A, b - 1)
    # print(c)
    if c == N:
        print(-1)
        continue
    # print(s[b], b, N, c[i])
    # x = s[b - 1] + (b - 1) * (N - c[b - 1])
    x = s[c] + (b - 1) * (N - c)
    print(x + 1)
