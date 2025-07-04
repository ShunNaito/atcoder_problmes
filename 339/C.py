N = int(input())
A = list(map(int,input().split()))
sum_A = []
total = 0

for i in range(N):
    total += A[i]
    sum_A.append(total)

first = min(sum_A)
if first < 0:
    A.insert(0, -first)
print(sum(A))