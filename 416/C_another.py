def func(n, progress, r, S):
    if r == 0:
        result.append(progress)
        return
    for i in range(n):
        func(n, progress + S[i], r - 1, S)

N, K, X = map(int,input().split())
S = []
for _ in range(N):
    S.append(input())

result = []
func(N, "", K, S)

# print(result)
result.sort()
# print(result)

print(result[X - 1])