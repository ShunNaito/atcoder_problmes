# C++に変換するとACになる
N = int(input())
A = list(map(int,input().split()))

number_count = []

i = 0
while i < N:
    number = A[i]
    j = i
    while j < N and A[j] == number:
        j += 1
    number_count.append([number, j - i])
    i = j

i = 0
while i < len(number_count):
    # print(number_count)
    # j = 0
    # if number_count[i][1] == 0
    if number_count[i][1] >= 4:
        number_count[i][1] -= 4
        if i - 1 >= 0 and number_count[i][1] == 0 and i + 1 < len(number_count):
            j = 1
            while i - j >= 0 and number_count[i - j][1] == 0:
                j += 1
            k = 1
            while i + k < len(number_count) and number_count[i + k][1] == 0:
                k += 1
            if number_count[i - j][0] == number_count[i + k][0]:
                number_count[i - j][1] += number_count[i + k][1]
                number_count[i + k][1] = 0
                # del number_count[i + 1]
            # del number_count[i]
            # i -= 1
            i -= j
    else:
        i += 1

ans = 0
for i in range(len(number_count)):
    ans += number_count[i][1]

print(ans)