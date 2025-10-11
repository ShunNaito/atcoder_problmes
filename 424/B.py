N, M, K = map(int,input().split())
answers = [0] * N
people = []

for _ in range(K):
    A, B = map(int,input().split())
    answers[A - 1] += 1
    if answers[A - 1] == M:
        people.append(A)

print(*people)


