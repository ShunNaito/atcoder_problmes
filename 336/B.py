N = int(input())

bin_N = bin(N)
i = 0
bin_N_reverse = bin_N[::-1]
count = 0

while bin_N_reverse[i] == "0":
    count += 1
    i += 1

print(count)
