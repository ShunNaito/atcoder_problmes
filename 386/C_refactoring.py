K = int(input())
S = input()
T = input()

# 1. Sの長さがT-1の時、一致していない場合にT側を一度だけスキップする。
# 2. Sの長さがT+1の時、一致していない場合にS側を一度だけスキップする
# 3. Sの長さがTの時、一致していない場合にS側とT側両方を一度だけスキップする

def match(a, b):
    i = 0
    j = 0
    operate_counter = 0
    N = len(a)
    while i < N:
        if a[i] != b[j]:
            if operate_counter == 0:
                operate_counter += 1
                i -= len(b) - len(a)
            else:
                return "No"
        i += 1
        j += 1
    else:
        return "Yes"

if len(S) == len(T) - 1 or len(S) == len(T):
    ans = match(S, T)
elif len(S) == len(T) + 1:
    ans = match(T, S)
else:
    ans = "No"

print(ans)
