def average(scores):
    """점수 목록의 평균을 소수 둘째 자리까지 반올림해 돌려준다. 빈 목록이면 None."""
    if not scores:
        return None
    return round(sum(scores) / len(scores), 2)


def parse_scores(line):
    """공백으로 구분된 문자열을 정수 목록으로 바꾼다. 숫자가 아니면 ValueError."""
    try:
        return [int(token) for token in line.split()]
    except ValueError as exc:
        raise ValueError("점수는 정수만 입력할 수 있습니다.") from exc


def main():
    try:
        scores = parse_scores(input().strip())
    except ValueError as exc:
        print(exc)
        return
    avg = average(scores)
    if avg is None:
        print("점수 없음")
        return
    print(f"평균: {avg}")
    print(f"최고점: {max(scores)}")


if __name__ == "__main__":
    main()


# ---- 테스트 ----
def test_average():
    assert average([80, 90, 100]) == 90.0
    assert average([85, 90]) == 87.5
    assert average([]) is None


def test_parse_scores():
    assert parse_scores("80 90") == [80, 90]
    assert parse_scores("") == []
