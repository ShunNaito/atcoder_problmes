# https://qiita.com/_oga_/items/4b6d9c3681e2bfc47c91

def func(n, progress, r):
    if r == 0:
        # result.append(progress)
        print(progress)
        return
    for i in range(n):
        func(n, progress + str(i), r - 1)

result = []
func(4, "", 5)

# for i in range(len(result)):
#     print(result[i])

# for i in range(4):
#     for j in range(4):
#         for k in range(4):
#             for l in range(4):
#                 for m in range(4):
#                     print(i, j, k, l, m, sep="")