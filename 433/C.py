from collections import deque

S = list(map(int, input()))
right = deque(S)
left = []
ans = 0
center = []

while right:
    if not left or left[-1] == right[0]:
        left.append(right.popleft())
    elif left[-1] + 1 == right[0]:
        # print(left, right)
        while left and right and left[-1] + 1 == right[0]:
            ans += 1
            left.pop()
            center.append(right.popleft())
        else:
            left = center
            center = []
    else:
        left = []

print(ans)

    