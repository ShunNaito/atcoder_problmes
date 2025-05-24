# 各箱のmaxをの総和を全体の総和から引くほうが高速になりそう
N = int(input())
A = list(map(int,input().split()))
W = list(map(int,input().split()))
box = [[] for _ in range(N)]

for i in range(N):
    box[A[i] - 1].append(W[i])

cost = 0

for i in range(N):
    if len(box[i]) < 2:
        continue
    cost += sum(box[i]) - max(box[i])

print(cost)