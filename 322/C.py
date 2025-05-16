from collections import deque

N, M = map(int,input().split())
A = deque(map(int,input().split()))
# A = list(map(int,input().split()))

for i in range(1, N+1):
    if not A: break
    days = A[0] - i
    if days == 0:
        A.popleft()
        print(0)
    else:
        print(days)