N = int(input())
A = list(map(int,input().split()))

stack = []

for i in range(N):
    stack.append(A[i])
    if len(stack) < 4:
        continue
    if stack[-1] == stack[-2] == stack[-3] == stack[-4]:
        for _ in range(4):
            stack.pop()

print(len(stack))