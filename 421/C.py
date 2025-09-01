N = int(input())
S = input()
A_indexs = []
odd_numbers = []
even_numbers = []

for i in range(2 * N):
    if S[i] == "A":
        A_indexs.append(i)
    if i % 2 == 1:
        odd_numbers.append(i)
    else:
        even_numbers.append(i)

# print(A_indexs)

odd_diff = 0
for i in range(N):
    odd_diff += abs(A_indexs[i] - odd_numbers[i])

even_diff = 0
for i in range(N):
    even_diff += abs(A_indexs[i] - even_numbers[i])

ans = min(odd_diff, even_diff)
print(ans)
