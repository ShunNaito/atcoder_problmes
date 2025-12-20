N = int(input())
A = list(map(int,input().split()))

stack = []

for i in range(N):
    stack.append(A[i])
    while True:
        if len(stack) == 1:
            break
        elif stack[-1] != stack[-2]:
            break
        else:
            removedball = stack.pop()
            stack.pop()
            stack.append(removedball + 1)

# print(stack)
print(len(stack))

    
