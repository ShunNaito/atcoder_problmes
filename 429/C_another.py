from collections import defaultdict
N = int(input())

A = list(map(int,input().split()))

count = defaultdict(int)

for i in range(N):
    count[A[i]] += 1

total_A = len(A)
ans = 0

for v in count.values():
    comb = (v * (v - 1)) // 2
    ans += (total_A - v) * comb
        
print(ans)