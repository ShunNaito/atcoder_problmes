import bisect
from collections import defaultdict

N, M = map(int,input().split())
A = list(map(int,input().split()))
count = defaultdict(int)
unique_A = set(A)
A_count = []

for i in range(N):
    count[A[i]] += 1

unique_A = list(unique_A)
unique_A.sort()

for i in range(len(unique_A)):
    A_count.append(count[unique_A[i]])

total = [0] * (len(A_count) + 1)

for i in range(len(A_count)):
    total[i + 1] = total[i] + A_count[i]

ans = 0
# print(unique_A)
# print(total)
for i in range(len(unique_A)):
    right = bisect.bisect_left(unique_A, unique_A[i] + M)
    left = i
    # print(right, left)
    ans = max(ans, total[right] - total[left])

print(ans)


