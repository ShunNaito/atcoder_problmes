N, M = map(int,input().split())
A = list(map(int,input().split()))
A_sorted = sorted(A)
# S = list(input() for _ in range(N))
total_score = [i for i in range(1, N + 1)]
unsolved_problems = {}

for i in range(N):
    S = input()
    unsolved_problems_scores = []
    for j in range(M):
        if S[j] == "o":
            total_score[i] += A[j]
        else:
            unsolved_problems_scores.append(A[j])
    else:
        unsolved_problems_scores.sort(reverse=True)
        unsolved_problems[i] = unsolved_problems_scores

# print(unsolved_problems)

max_total_score = max(total_score)

for i in range(N):
    # if total_score[i] < max_total_score:
    current_score = total_score[i]
    ans = 0
    while current_score < max_total_score:
        current_score += unsolved_problems[i][ans]
        ans += 1

    print(ans)

