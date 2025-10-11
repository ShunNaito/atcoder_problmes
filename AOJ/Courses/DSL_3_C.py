# import sys
# N, Q = map(int, sys.stdin.readline().split())
# a = list(map(int, sys.stdin.readline().split()))
# x = list(map(int, sys.stdin.readline().split()))
N, Q = map(int,input().split())
a = list(map(int,input().split()))
x = list(map(int,input().split()))

for i in range(Q):
    counter = 0
    total_counter = 0
    ans = 0
    total = 0
    right = 0
    # x_i = x[i]
    for left in range(N):
        while right < N and total + a[right] <= x[i]:
            total += a[right]
            counter += 1
            right += 1
        
        total_counter += counter
        # ans += right - left
        

        if left == right:
            right += 1
        else:
            total -= a[left]
            counter -= 1
    
    print(total_counter)
    # print(ans)