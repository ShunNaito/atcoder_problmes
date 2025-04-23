N = int(input())
login_status = False
authentication_error_cnt = 0

for i in range(N):
    S = input()
    if S == "login":
        login_status = True
    elif S == "logout":
        login_status = False
    elif S == "public":
        continue
    else:
        if login_status == False:
            authentication_error_cnt += 1

print(authentication_error_cnt)
    