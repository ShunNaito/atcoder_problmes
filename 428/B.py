import re

N, K = map(int,input().split())
S = input()
substrings_count = {}

for i in range(N - K + 1):
    substrings = S[i:i + K]
    if substrings in substrings_count:
        continue
    count = len(re.findall('(?=(' + substrings + '))', S))
    substrings_count[substrings] = count

max_count = max(substrings_count.values())
print(max_count)
ans = []
for key, values in substrings_count.items():
    if values == max_count:
        ans.append(key)

ans.sort()
print(*ans)