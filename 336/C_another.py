from collections import deque

N = int(input())

even_numbers = [str(i) for i in range(0, 9, 2)]

if N == 1:
    print("0")
    exit()

N = N - 1

answer = deque()

while N > 0:
    reminder = N % 5
    N = N // 5
    answer.appendleft(reminder)

answer = [even_numbers[num] for num in answer]
print(int("".join(answer)))
