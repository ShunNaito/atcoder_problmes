N = int(input())
A = list(map(int,input().split()))
M = int(input())
B = list(map(int,input().split()))
L = int(input())
C = list(map(int,input().split()))
Q = int(input())
X = list(map(int,input().split()))
total = set()

for i in range(N):
    for j in range(M):
        for k in range(L):
            total.add(A[i] + B[j] + C[k])

for i in range(Q):
    if X[i] in total:
        print("Yes")
    else:
        print("No")

# TLE
# for i in range(Q):
#     for j in range(N):
#         for k in range(M):
#             for l in range(L):
#                 if X[i] == A[j] + B[k] + C[l]:
#                     print("Yes")
#                     break
#             else:
#                 continue
#             break
#         else:
#             continue
#         break
#     else:
#         print("No")
