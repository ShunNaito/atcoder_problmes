from collections import defaultdict

N = int(input())

A = list(map(int,input().split()))


def solve(seq):
    three = defaultdict(int)
    seven = defaultdict(int)
    ans = 0

    for i in range(N):
        if seq[i] % 7 == 0:
            three[seq[i] // 7] += 1
        if seq[i] % 3 == 0:
            seven[seq[i] // 3] += 1
        if seq[i] % 5 == 0:
            quotient = seq[i] // 5
            ans += three[quotient] * seven[quotient]
    
    return ans

print(solve(A) + solve(list(reversed(A))))
