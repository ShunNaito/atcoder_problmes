A, B = map(int,input().split())

# x A B → min(A, B) - abs(A - B)
# A x B → if (A + B) % 2 == 0: (A + B) / 2
# A B x → max(A, B) + abs(A - B)

ans = set()

ans.add(min(A, B) - abs(A - B))
if (A + B) % 2 == 0: ans.add((A + B) / 2)
ans.add(max(A, B) + abs(A - B))

print(len(ans))
