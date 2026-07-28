N, M = map(int,input().split())
A = list(map(int,input().split()))

if M >= sum(A):
    print("infinite")
    exit()

left = 0
right = max(A)

ans = 0
while left <= right:
    mid = (left + right) // 2
    total = 0
    for i in range(N):
        total += min(mid, A[i])
        
    if total <= M:
        ans = mid
        left = mid + 1
    else:
        right = mid - 1

print(ans)