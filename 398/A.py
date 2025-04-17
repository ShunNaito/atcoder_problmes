N = int(input())
middle_index = N // 2
palindrome = list("-" * N)

if N % 2 == 0:
    palindrome[middle_index-1:middle_index+1] = ["=", "="]
else:
    palindrome[middle_index] = "="
    
print("".join(palindrome))