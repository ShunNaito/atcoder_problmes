from queue import Queue
T = int(input())

for _ in range(T):

    N, D = map(int,input().split())
    A = list(map(int,input().split()))
    B = list(map(int,input().split()))

    # que = Queue()
    restaurant_eggs = 0
    total_B = 0
    total_A = 0
    for i in range(N):
        total_B += B[i]
        restaurant_eggs += A[i]
        restaurant_eggs -= B[i]
        # for j in range(A[i]):
        #     que.put(1)
        # for j in range(B[i]):
        #     que.get()
        if i - D >= 0:
            total_A += A[i - D]
            if total_B < total_A:
                restaurant_eggs -= (total_A - total_B)
                total_B = total_A
            # for _ in range(A[i - D] - total_B):
            #     total_B += que.get()
            # else:
            #     total_B = 0
    # print(que.qsize())
    print(restaurant_eggs)

    

    