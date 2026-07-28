N = int(input())
P = list(map(int,input().split()))
Q = int(input())

person_position = {}

for i in range(N):
    person_position[P[i]] = i


for i in range(Q):
    A, B = map(int,input().split())
    if person_position[A] < person_position[B]:
        print(A)
    else:
        print(B)