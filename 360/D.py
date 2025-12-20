N, T = map(int,input().split())
S = list(input())
X = list(map(int,input().split()))
positive = []
negative = []

for i in range(N):
    if S[i] == "1":
        positive.append(X[i])
    else:
        negative.append(X[i])

positive.sort()
negative.sort()
        
min_j = 0
max_j = 0
ans = 0
for i in range(len(positive)):
    while min_j < len(negative) and negative[min_j] < positive[i]:
        min_j += 1
    while max_j < len(negative) and (negative[max_j] - positive[i]) <= T * 2:
        max_j += 1
    ans += max_j - min_j

print(ans)

        
