N = int(input())
giant = [list(map(int,input().split())) for _ in range(N)]
maximum_head_length = 0

for i in range(N):
    head_length = giant[i][1] - giant[i][0]
    maximum_head_length = max(maximum_head_length, head_length)

ans = 0
for i in range(N):
    ans += giant[i][0]

print(ans + maximum_head_length)
