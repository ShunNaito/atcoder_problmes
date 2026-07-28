from collections import defaultdict
S = input()

characters = defaultdict(int)

for char in S:
    characters[char] += 1

for key, value in characters.items():
    if value == 1:
        ans = S.index(key) + 1
        print(ans)
