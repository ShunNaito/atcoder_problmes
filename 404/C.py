import sys
sys.setrecursionlimit(10 ** 6) 
# 頂点 v を始点とした深さ優先探索
def dfs(v, G, seen):
    seen[v] = True
    if not G[v]:
        if v != 0:
            return False
        if not all(seen):
            return False
        for i in range(N):
            if G[i]:
                return False
        else:
            return True
    # G[v] に含まれる頂点 v2 について、
    next_v =  G[v].pop()
    G[next_v].remove(v)
    return dfs(next_v, G, seen)

# main
# 入力を受け取る
N, M = map(int, input().split())
G = [set() for _ in range(N)]  # グラフを表現する隣接リスト
for i in range(M):
    a, b = map(int, input().split())
    a, b = a - 1, b - 1
    # 頂点 a から頂点 b への辺を隣接リストに入れる
    G[a].add(b)
    G[b].add(a)

seen = [False for _ in range(N)]    # seen[v]：頂点 v が黒く塗られいているなら true, そうでないなら false
# 頂点 0 を始点として深さ優先探索を開始する
ans = dfs(0, G, seen)

if ans:
    print("Yes")
else:
    print("No")

