from collections import defaultdict

N = int(input())

A = list(map(int,input().split()))

i_counter1 = defaultdict(int)
k_counter1 = defaultdict(int)

for i in range(N):
    if A[i] % 7 == 0:
        i_counter1[A[i] // 7] += 1
    if A[i] % 3 == 0:
        k_counter1[A[i] // 3] += 1
    else:
        continue

i_counter2 = i_counter1.copy()
k_counter2 = k_counter1.copy()
min_j = 0
    
for i in range(N):
    if A[i] % 7 == 0:
        i_counter1[A[i] // 7] -= 1
    if A[i] % 3 == 0:
        k_counter1[A[i] // 3] -= 1
    if A[i] % 5 == 0:
        quotient = A[i] // 5
        # print(i_counter1, k_counter1, quotient)
        min_j += i_counter1[quotient] * k_counter1[quotient]

# print(min_j)
# print(i_counter1, k_counter1)
# print(i_counter2, k_counter2)

max_j = 0

for i in range(N - 1, -1, -1):
    if A[i] % 7 == 0:
        i_counter2[A[i] // 7] -= 1
    if A[i] % 3 == 0:
        k_counter2[A[i] // 3] -= 1
    if A[i] % 5 == 0:
        quotient = A[i] // 5
        max_j += i_counter2[quotient] * k_counter2[quotient]

# print(i_counter1, k_counter1)
# print(i_counter2, k_counter2)

print(min_j + max_j)



        
