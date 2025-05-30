N = int(input())
P = list(map(int,input().split()))
Q = list(map(int,input().split()))

# TLEの例 O(N^2)
# for i in range(1, N + 1):
#     print(Q[P[Q.index(i)] - 1])

PQ = {}

for seen_person, bib in zip(P, Q):
    PQ[bib] = seen_person

for i in range(1, N + 1):
    print(Q[PQ[i] - 1])