S, A, B, X = map(int,input().split())

total = 0

# while X > A + B:
#     X -= A
#     X -= B

quotient = X // (A + B)
total += quotient * S * A
reminder = X % (A + B)

if reminder > A:
    reminder = A
total += reminder * S

print(total)


