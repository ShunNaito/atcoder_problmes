N = int(input())
A = list(map(int,input().split()))

number_count = [[A[0], 1]]

for i in range(1, N):
    if not number_count or number_count[-1][0] != A[i]:
        number_count.append([A[i], 1])
    else:
        number_count[-1][1] += 1
        if number_count[-1][1] == 4:
            number_count.pop()

ans = 0
for i in range(len(number_count)):
    ans += number_count[i][1]

print(ans)


