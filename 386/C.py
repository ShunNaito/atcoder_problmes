K = int(input())
S = input()
T = input()

# 1. Sの長さがT-1の時、一致していない場合にT側を一度だけスキップする。
# 2. Sの長さがT+1の時、一致していない場合にS側を一度だけスキップする
# 3. Sの長さがTの時、一致していない場合にS側とT側両方を一度だけスキップする

i = 0
j = 0
counter = 0

if len(S) == len(T) - 1:
    while i < len(S):
        if S[i] == T[j]:
            i += 1
            j += 1
        else:
            if counter == 0:
                counter += 1
                j += 1
            else:
                print("No")
                break
    else:
        print("Yes")
elif len(S) == len(T) + 1:
    while j < len(T):
        if S[i] == T[j]:
            i += 1
            j += 1
        else:
            if counter == 0:
                counter += 1
                i += 1
            else:
                print("No")
                break
    else:
        print("Yes")
elif len(S) == len(T):
    while i < len(S):
        if S[i] == T[j]:
            i += 1
            j += 1
        else:
            if counter == 0:
                counter += 1
                i += 1
                j += 1
            else:
                print("No")
                break
    else:
        print("Yes")
else:
    print("No")