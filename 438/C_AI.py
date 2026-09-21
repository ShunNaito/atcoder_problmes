N = int(input())
A = list(map(int, input().split()))

# stack: [[value, count], ...]
stack = []

for value in A:
    # 直前と同じ値なら個数を増やす
    if stack and stack[-1][0] == value:
        stack[-1][1] += 1
    else:
        stack.append([value, 1])

    # 4個以上なら消す処理を繰り返す
    while stack and stack[-1][1] >= 4:
        stack.pop()

        # 消した結果、前後が同じ値なら結合
        if len(stack) >= 2 and stack[-1][0] == stack[-2][0]:
            print("hogehoge")
            stack[-2][1] += stack[-1][1]
            stack.pop()
        else:
            break

# 残った個数の合計
ans = sum(count for _, count in stack)
print(ans)
