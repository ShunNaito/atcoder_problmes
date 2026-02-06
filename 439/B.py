def replace(N):
    digits = list(str(N))
    result = [int(x) ** 2 for x in digits]
    return sum(result)


N = int(input())

happy = set()

while N != 1 and N not in happy:
    happy.add(N)
    N = replace(N)

if N == 1:
    print("Yes")
else:
    print("No")

