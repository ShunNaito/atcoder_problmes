N = int(input())
A = list(map(int,input().split()))
count = [0] * (10 ** 6 + 1)

for i in range(N):
    count[A[i]] += 1

total = sum(A)
B = []

for i in range(len(count)):
    total = total - (i * count[i])
    B.append(total)

ans = []
for i in range(N):
    ans.append(B[A[i]])
    
print(*ans)
