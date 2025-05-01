N = int(input())
S = []

for i, value in enumerate(range(N)):
    S.append([i + 1] + [input().count('o')])

S.sort(key=lambda x: x[1], reverse=True)

for num, value in S:
    print(num)

# for i in range(N):
#     S[i].append(i + 1)

# S.sort(key=lambda x: x[0])

# print(S)