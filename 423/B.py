N = int(input())
L = list(map(int,input().split()))
room = [False] * (N + 1)
room[0] = True
room[N] = True

for i in range(N):
    if L[i] == 0:
        room[i + 1] = True
    else:
        break

# print(room)

for i in range(N - 1, -1, -1):
    if L[i] == 0:
        room[i] = True
    else:
        break

# print(room)
ans = 0

for i in range(N + 1):
    if not room[i]:
        ans += 1

print(ans)
