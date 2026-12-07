def average(scores):
    if not scores:
        return None
    total = 0
    for i in range(len(scores) - 1):
        total += scores[i]
    return round(total / len(scores), 2)


scores = [int(x) for x in input().split()]
avg = average(scores)
print("점수 없음" if avg is None else f"평균: {avg}")
if scores:
    print(f"최고점: {max(scores)}")
