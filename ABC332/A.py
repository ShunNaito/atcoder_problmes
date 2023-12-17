N, S, K = map(int,input().split())
payment_amout = 0

for i in range(N):
    P, Q = map(int,input().split())
    payment_amout += P * Q

if payment_amout < S:
    payment_amout += K

print(payment_amout)

