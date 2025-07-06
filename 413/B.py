import itertools

N = int(input())
S = list(input() for _ in range(N))

joined_S = set()

for fragmentary_S in itertools.permutations(S, 2):
    joined_S.add("".join(fragmentary_S))

print(len(joined_S))
