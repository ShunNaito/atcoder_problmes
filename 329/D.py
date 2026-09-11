N, M = map(int,input().split())

A = list(map(int,input().split()))

votes = [0] * (N + 1)
winner = N

for i in range(M):
    votes[A[i] - 1] += 1
    if votes[A[i] - 1] > votes[winner]:
        winner = A[i] - 1
    elif votes[A[i] - 1] == votes[winner] and A[i] - 1 < winner:
        winner = A[i] - 1
    print(winner + 1)
