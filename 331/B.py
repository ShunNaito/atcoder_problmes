# 考え方メモ
# 総当たりで考える
# N以下までは最も1個あたりの単価が低いものを選択し、
# その後に残りを上回る
# 6 8 12
# 0-3 0-2 0-2 N以上を満たし、最小のもの
import math

N, S, M, L = map(int,input().split())
S_max_num = math.ceil(N / 6)
M_max_num = math.ceil(N / 8)
L_max_num = math.ceil(N / 12)
ans = S * S_max_num
# print(S_max_num, M_max_num, L_max_num)

for i in range(S_max_num + 1):
    for j in range(M_max_num + 1):
        for k in range(L_max_num + 1):
            if i * 6 + j * 8 + k * 12 >= N:
                ans = min(ans, i * S + j * M + k * L)

print(ans)
    