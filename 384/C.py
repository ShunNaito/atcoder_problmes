# 部分列の全通り
# 1. 組み合わせを洗い出す
# 2. bitを使う=2進数で表す
# 3. 1と考え方は同じだが、空の文字列を使う

participants = []

# 1
# import itertools

# for i in range(1, 6):
#     for combination in itertools.combinations('ABCDE', i):
#         participants.append("".join(list(combination)))

# 2
for i in range(1, 32):
    name = ""
    for j in range(5):
        if i & (1 << j):
            name += "ABCDE"[j]
    participants.append(name)

# 以下、3の実装
# A = ["", "A"]
# B = ["", "B"]
# C = ["", "C"]
# D = ["", "D"]
# E = ["", "E"]

# for i in range(len(A)):
#     for j in range(len(B)):
#         for k in range(len(C)):
#             for l in range(len(D)):
#                 for m in range(len(E)):
#                     participants.append(A[i] + B[j] + C[k] + D[l] + E[m])

# participants.remove("")

scores = {}
a, b, c, d, e = map(int,input().split())

for name in participants:
    score = 0
    if "A" in name:
        score += a
    if "B" in name:
        score += b
    if "C" in name:
        score += c
    if "D" in name:
        score += d
    if "E" in name:
        score += e
    scores[name] = score

sorted_scores = sorted(scores.items(), key=lambda x: (-x[1], x[0]))

for i in range(31):
    print(sorted_scores[i][0])
