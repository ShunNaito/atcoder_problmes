import heapq
T = int(input())

for _ in range(T):
    N = int(input())
    R = list(map(int,input().split()))
    R_with_index = []
    for i, v in enumerate(R):
        R_with_index.append((v, i))
    # asc_R.sort(key=lambda x: x[1])
    ans = 0
    heapq.heapify(R_with_index)
    while R_with_index:
        target = heapq.heappop(R_with_index)
        min_index = target[1]
        if target[0] != R[min_index]:
            continue
        # print(target)
        if min_index - 1 >= 0 and (R[min_index - 1] - R[min_index]) > 1:
            add = R[min_index - 1] - R[min_index] - 1
            R[min_index - 1] -= add
            ans += add
            heapq.heappush(R_with_index, (R[min_index - 1], min_index - 1))
        if min_index + 1 <= (N - 1) and (R[min_index + 1] - R[min_index]) > 1:
            add = R[min_index + 1] - R[min_index] - 1
            R[min_index + 1] -= add
            ans += add
            heapq.heappush(R_with_index, (R[min_index + 1], min_index + 1))
    print(ans)

        