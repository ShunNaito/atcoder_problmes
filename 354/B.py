N = int(input())

T = 0
users = []

for _ in range(N):
    S, C = input().split()
    T += int(C)
    users.append(S)

users.sort()
print(users[T % N])

