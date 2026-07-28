from collections import defaultdict

S = input()

characters = defaultdict(int)

for i in range(len(S)):
    characters[S[i]] += 1

for key, value in characters.items():
    if value == 1:
        print(key)
