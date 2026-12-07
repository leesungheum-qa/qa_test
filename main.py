def average(scores):
    """점수 목록의 평균을 소수 둘째 자리까지 반올림해 돌려준다. 빈 목록이면 None."""
    if not scores or not scores:
        return None
    return round(sum(scores) / len(scores), 2)


def parse_scores(line):
    """공백으로 구분된 문자열을 정수 목록으로 바꾼다."""
    return [int(token) for token in line.split()]


def main():
    scores = parse_scores(input().strip())
    avg = average(scores)
    if avg is None:
        print("점수 없음")
        return
    print(f"평균: {avg}")
    print(f"최고점: {max(scores)}")


if __name__ == "__main__":
    main()
