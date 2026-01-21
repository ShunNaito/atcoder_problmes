N = int(input())
T = list(map(int,input().split()))

horses = [(i + 1, T[i]) for i in range(N)]

horses.sort(key=lambda x: x[1])

ans = []

for i in range(0, 3):
    ans.append(horses[i][0])

print(*ans)
    