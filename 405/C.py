# import itertools

N = int(input())
A = list(map(int,input().split()))
# c = itertools.combinations(A, 2)
total = 0

# for v in c:
#     sum += v[0] * v[1]
max_total = sum(A)

for i in range(N):
    max_total -= A[i]
    total += A[i] * max_total

print(total)