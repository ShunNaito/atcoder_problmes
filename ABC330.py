N, passing_score = map(int,input().split())
examinees_scores = list(map(int,input().split()))
successful_examinees = [i >= passing_score for i in examinees_scores]
print(successful_examinees.count(True))
