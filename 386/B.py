S = input()

# ランレングス圧縮
compressed = []

i = 0

while i < len(S):
    # c = S[i]
    j = i + 1
    # while j < len(S) and S[j] == c:
    while j < len(S) and S[j] == S[i]:
        j += 1
    # compressed.append((c, j - i))
    compressed.append((S[i], j - i))
    i = j

ans = 0

for i in range(len(compressed)):
    if compressed[i][0] == "0":
        # https://atcoder.jp/contests/abc345/editorial/9562?lang=ja
        # この問題では関係ないかもしれないけれど、切り上げ誤差
        ans += (compressed[i][1] + 2 - 1) // 2
    else:
        ans += compressed[i][1]

print(ans)

