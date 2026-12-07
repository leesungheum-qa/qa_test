scores = [int(x) for x in input().split()]

total = 0
for s in scores:
    total += s
print(f"평균: {round(total / 5, 2)}")

total = 0
for s in scores:
    total += s
print(f"최고점: {max(scores)}")
