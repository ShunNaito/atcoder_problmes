# 貪欲法とういうらしい
# https://atcoder.jp/contests/abc349/editorial/9779
S = list(input().upper())
T = input()
count = 0
next_start = 0
end_x = False

if T[-1] == "X":
    T = T[:-1]
    end_x = True

# 部分列は順番を変えては行けないので単にif+inではだめ
for char in T:
    for i in range(next_start, len(S)):
        if char == S[i]:
            count += 1
            next_start = i + 1
            break

if count == 3:
    print("Yes")
elif count == 2 and end_x:
    print("Yes")
else:
    print("No")
