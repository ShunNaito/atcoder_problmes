A = int(input())
N = int(input())
base_10_palindromes = []

for i in range(1, 10 ** 6):
    i = str(i)
    even_num = i + i[::-1]
    if int(even_num) <= N:
        base_10_palindromes.append(int(even_num))
    odd_num = i + i[:-1][::-1]
    if int(odd_num) <= N:
        base_10_palindromes.append(int(odd_num))

ans = 0

for base_10_palindrome in base_10_palindromes:
    dividend = base_10_palindrome
    base_A_palindrome = ""
    while True:
        quotient = dividend // A
        remainder = dividend % A
        base_A_palindrome += str(remainder)
        if quotient == 0:
            break
        dividend = quotient

    start = 0
    end = len(base_A_palindrome) - 1
    while start < end:
        if base_A_palindrome[start] == base_A_palindrome[end]:
            start += 1
            end -= 1
        else:
            break
    if start < end:
        continue
    ans += base_10_palindrome

print(ans)
