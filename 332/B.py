K, G, M = map(int,input().split())
glass = 0
mug = 0

for _ in range(K):
    if glass == G:
        glass = 0
    elif mug == 0:
        mug = M
    else:
        # マグカップが空になるか
        # グラスがいっぱいになるまで
        transfer = min(G - glass, mug)
        mug -= transfer
        glass += transfer

print(glass, mug)
    