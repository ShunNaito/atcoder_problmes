N = int(input())
A = list(map(int,input().split()))
current_position = 0
target_position = A[0]
next_position = 0

while target_position < N:
    if current_position + 1 == target_position:
        break
    for i in range(current_position + 1, target_position):
        next_position = max(next_position, i + A[i])
    current_position = target_position - 1
    target_position = next_position

if target_position >= N:
    print(N)
else:
    print(current_position + 1)

# print(min(current_position + 1, N))


