N = int(input())
P = list(map(int,input().split()))
r = 1
rank = [0] * N

while r <= N:
    maxIndex = [index for index, value in enumerate(P) if value == max(P)]
    for i in maxIndex:
        rank[i] = r
        P[i] = 0
        
    r += len(maxIndex)

for i in rank:
    print(i)
