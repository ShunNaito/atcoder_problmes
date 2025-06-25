N = int(input())
S = input()
slash_indexes = []

for i in range(N):
    if S[i] == "/":
        slash_indexes.append(i)

contiguous_substring = []

for slash_index in slash_indexes:
    i = 1
    while True:
        if slash_index - i < 0 or slash_index + i >= N:
            break
        if S[slash_index - i] != "1" or S[slash_index + i] != "2":
            break
        i += 1
    contiguous_substring.append(i - 1)

ans = max(contiguous_substring) * 2 + 1
print(ans)

        
