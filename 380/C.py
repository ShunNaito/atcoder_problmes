N, K = map(int,input().split())
S = input()
T = [""] * 4
# print(T)
chunk1_l = []
chunk1_r = []
if S[0] == "1": chunk1_l.append(0)

for i in range(1, N):
    if S[i-1] == "0" and S[i] == "1":
        chunk1_l.append(i)

for i in range(0, N - 1):
    if S[i] == "1" and S[i+1] == "0":
        chunk1_r.append(i)

if S[N-1] == "1": chunk1_r.append(N-1)

T[0] = S[:chunk1_r[K-2] + 1]
T[2] = S[chunk1_r[K-2] + 1:chunk1_l[K-1]]
T[1] = S[chunk1_l[K-1]:chunk1_r[K-1] + 1]
T[3] = S[chunk1_r[K-1] + 1:]

print("".join(T))