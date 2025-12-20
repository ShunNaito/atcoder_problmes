N = int(input())

even_number = [str(i) for i in range(0, 10, 2)]
# print(even_number)
def func(n, progress, r):
    if r == 0:
        # print(progress)
        result.append(int(progress))
        return
    for i in range(n):
        func(n, progress + even_number[i], r - 1)

result = []
func(5, "", 11)
# result.sort
print(result[N - 1])