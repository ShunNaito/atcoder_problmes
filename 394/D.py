S = input()
stack = []
colorful_start_brackets = ["(", "[", "<"]
colorful_brackets = ["()", "[]", "<>"]
ans = False

for i in range(len(S)):
    if S[i] in colorful_start_brackets:
        stack.append(S[i])
    else:
        if len(stack) == 0:
            break
        colorful_start_bracket = stack.pop()
        if colorful_start_bracket + S[i] not in colorful_brackets:
            break
else:
    ans = True
        
if len(stack) == 0 and ans:
    print("Yes")
else:
    print("No")
