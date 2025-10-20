Q = int(input())
stack = []
bias = 0
bad = False

for _ in range(Q):
    num, *c = input().split()
    num = int(num)
    if num == 1:
        c = c[0]
        if c == "(":
            bias += 1
        else:
            bias -= 1
        stack.append(c)
        if bias < 0 and not bad:
            bad = True
            bad_index = len(stack) - 1
    else:
        last_bracket = stack.pop()
        if bad and len(stack) == bad_index:
            bad = False
        if last_bracket == "(":
            bias -= 1
        else:
            bias += 1
    if bias == 0 and not bad:
        print("Yes")
    else:
        print("No")
