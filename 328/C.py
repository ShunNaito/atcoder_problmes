N, Q = map(int,input().split())
S = input()
S_pair = []

for i in range(N-1):
    if S[i] == S[i+1]:
        S_pair.append(1)
    else:
        S_pair.append(0)

S_pair_total = []
total = 0

for i in S_pair:
    total += i
    S_pair_total.append(total)
    # S_pair_total.append(sum(S_pair[:i]))

# print(S_pair_total)

for _ in range(Q):
    l, r = map(int,input().split())
    if r - 2 < 0:
        print(0)
    elif l - 2 < 0:
        print(S_pair_total[r-2])
    else:
        print(S_pair_total[r-2] - S_pair_total[l-2])