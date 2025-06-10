N = int(input())
A = list(map(int,input().split()))
max_num = 0

for i in range(1, 101):
    current_count = len([num for num in A if num >= i])
    if current_count >= i:
        max_num = i

print(max_num)