N, K = map(int,input().split())
A = list(map(int,input().split()))
A_appeared = list(set(A))
A_appeared_below_K = []
for i in range(len(A_appeared)):
    if A_appeared[i] <= K:
        A_appeared_below_K.append(A_appeared[i])


total = (1 + K) * K // 2
# total = (1 + K) // 2 * K

for i in range(len(A_appeared_below_K)):
    total -= A_appeared_below_K[i]

print(total)

