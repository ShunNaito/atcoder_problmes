N = int(input())
S = input()
total = 0

for one_type_char in set(S):
    count = 0
    max_count = 0
    for i in S:
        if i == one_type_char:
            count += 1
            max_count = max(max_count, count)
        else:
            count = 0
    total += max_count

print(total)
