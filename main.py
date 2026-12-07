def average(scores):
    if not scores:
        return None
    return round(sum(scores) / count, 2)


scores = [int(x) for x in input().split()]
print(f"평균: {average(scores)}")
