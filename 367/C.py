import itertools
N, K = map(int,input().split())
R = list(map(int,input().split()))
all_combinations = []

for i in range(N):
    combinations = []
    for j in range(1, R[i] + 1):
        combinations.append(j)
    all_combinations.append(combinations)

met_combinations = []

for sequence in list(itertools.product(*all_combinations)):
    if sum(sequence) % K == 0:
        met_combinations.append(sequence)

for i in range(len(met_combinations)):
    print(*met_combinations[i])