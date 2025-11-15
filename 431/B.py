X = int(input())
N = int(input())
W = list(map(int,input().split()))
Q = int(input())
install_count = [0] * N
ans = X

for i in range(Q):
    P = int(input())
    install_count[P - 1] += 1

    if install_count[P - 1] % 2 == 1:
        ans += W[P - 1]
    else:
        ans -= W[P - 1]
    
    print(ans)

