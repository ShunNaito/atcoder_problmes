N = int(input())

repunit = ["1" * i for i in range(1, 13)]

total = set()

for i in range(12):
    for j in range(12):
        for k in range(12):
            total.add(int(repunit[i]) + int(repunit[j]) + int(repunit[k]))

total_sorted = sorted(list(total))
print(total_sorted[N - 1])