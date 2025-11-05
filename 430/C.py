N, A, B = map(int,input().split())
S = input()

ans = 0
min_right = 0
max_right = 0
a_count = 0
b_count = 0

for left in range(N):
    while min_right < N and a_count < A:
        if S[min_right] == "a":
            a_count += 1
        min_right += 1
    
    while max_right < N:
        if S[max_right] == "b":
            b_count += 1
        if b_count >= B:
            b_count -= 1
            break
        max_right += 1
    
    if a_count >= A and b_count < B and max_right >= min_right:
        ans += max_right - min_right + 1

    if S[left] == "a":
        a_count -= 1
    else:
        b_count -= 1

print(ans)