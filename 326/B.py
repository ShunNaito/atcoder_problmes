N = int(input())

while True:
    if int(str(N)[0]) * int(str(N)[1]) == int(str(N)[2]):
        print(N)
        break
    N += 1
