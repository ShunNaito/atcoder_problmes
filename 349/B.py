from collections import defaultdict
S = input()
alphabets = [chr(ord("a")+i) for i in range(26)]
frequency = defaultdict(int)

for char in S:
    frequency[char] += 1

for i in range(1, len(S) + 1):
    count = 0
    for value in frequency.values():
        if i == value:
            count += 1
    if count != 0 and count != 2:
        print("No")
        break
else:
    print("Yes")

