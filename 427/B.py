N = int(input())
memo = [-1] * (N + 1)

def func(num):
    return sum([int(digit) for digit in str(num) ])

def calculate_A(N):
    if memo[N] != -1:
        return memo[N]
    if N == 0:
        return 1
    elif N == 1:
        memo[N] = func(calculate_A(N - 1))
        return memo[N]
    else:
        memo[N] = func(calculate_A(N - 1)) + calculate_A(N - 1)
        return memo[N]

result = calculate_A(N)
print(result)
