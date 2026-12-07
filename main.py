scores = [int(x) for x in input().split()]
if len(scores) == 0:
    print("점수 없음")
else:
    acc = 0
    top = scores[0]
    for value in scores:
        acc += value
        if value > top:
            top = value
    print(f"평균: {round(acc / len(scores), 2)}")
    print(f"최고점: {top}")
