S = list(input())

t_index = []

for i in range(len(S)):
    if S[i] == "t":
        t_index.append(i)

ans = []
# if t_index >= 3:
for i in range(len(t_index) - 2):
    for j in range(i + 2, len(t_index)):
        t = S[t_index[i]:t_index[j] + 1]
        # print(t)
        x = j - i + 1
        ans.append((x - 2) / (len(t) - 2))

if ans:
    print(max(ans))
else:
    print(0)
