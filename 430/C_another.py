import bisect

N, A, B = map(int,input().split())

S = input()

S_a = [1 if x == "a" else 0 for x in S]
S_b = [1 if x == "b" else 0 for x in S]

accumulate_sum_a = [0] * (N + 1)
accumulate_sum_b = [0] * (N + 1)

for i in range(N):
    accumulate_sum_a[i + 1] = accumulate_sum_a[i] + S_a[i]
    accumulate_sum_b[i + 1] = accumulate_sum_b[i] + S_b[i]

ans = 0
for i in range(N):
    r_min = bisect.bisect_left(accumulate_sum_a, A + accumulate_sum_a[i])
    r_max = bisect.bisect_left(accumulate_sum_b, B + accumulate_sum_b[i]) - 1
    ans += max(0, r_max - r_min + 1)

print(ans)
