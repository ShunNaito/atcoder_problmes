import math
N = int(input())

carpet = ["#"]

def convert(carpet):
    # print(len(carpet))
    level = round(math.log(len(carpet), 3))
    # print(level)
    next_level = level + 1
    result = ["" for _ in range(3 ** next_level)]

    for i in range(3 ** next_level):
        for j in range(3 ** next_level):
            if 3 ** level <= i < 2 * (3 ** level) and 3 ** level <= j < 2 * (3 ** level):
                result[i] += "."
            else:
                result[i] += carpet[i % (3 ** level)][j % (3 ** level)]
    return result

for _ in range(N):
    carpet = convert(carpet)

for row in carpet:
    print(row)