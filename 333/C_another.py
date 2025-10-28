N = int(input())
length = 1

total = set()
counter = 0

while len(total) < N:
    for i in range(1, length + 1):
        for j in range(1, length + 1):
            total.add(int("1" * i) + int("1" * j) + int("1" * length))
    else:
        length += 1

total_sorted = sorted(list(total))
print(total_sorted[N - 1])
