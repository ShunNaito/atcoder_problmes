Q = int(input())
cards = [0] * 100

for _ in range(Q):
    query = list(map(int, input().split()))
    if len(query) == 2:
        cards.append(query[1])
    else:
        print(cards.pop())
