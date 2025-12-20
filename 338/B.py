import collections

S = input()

c = collections.Counter(S)

max_count = c.most_common()[0][1]
ans = []

for char, count in c.items():
    if count == max_count:
        ans.append(char)

ans.sort()

print(ans[0])
