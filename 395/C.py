# 解法1 各数字（10^6)のすべてのインデックスを格納し、処理する
# 解法2 各数字のインデックスを保持し、重複したらその時に距離を計算する
pos = [[] for _ in range(10 ** 6 + 1)]
N = int(input())
A = list(map(int,input().split()))
ans = N + 1

for i in range(N):
    pos[A[i]].append(i)

for i in range(len(pos)):
    if len(pos[i]) < 2:
        continue
    else:
        for j in range(len(pos[i]) - 1):
            ans = min(ans, pos[i][j + 1] - pos[i][j] + 1)

if ans == N + 1:
    print(-1)
else:
    print(ans)