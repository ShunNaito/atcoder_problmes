N,K = map(int,input().split())
S = input()
# split
idx = [0] + [i for i in range(1,N) if S[i-1]!=S[i]] + [N]
print(idx)
splited_S = [S[idx[i]:idx[i+1]] for i in range(len(idx)-1)]
print(splited_S)