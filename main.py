def calc_mean(jumsu):
    """점수 목록의 평균을 소수 둘째 자리까지 반올림해 돌려준다. 빈 목록이면 None."""
    if not jumsu:
        return None
    return round(sum(jumsu) / len(jumsu), 2)


def parse_jumsu(line):
    """공백으로 구분된 문자열을 정수 목록으로 바꾼다."""
    return [int(piece) for piece in line.split()]


def main():
    jumsu = parse_jumsu(input().strip())
    mean_val = calc_mean(jumsu)
    if mean_val is None:
        print("점수 없음")
        return
    print(f"평균: {mean_val}")
    print(f"최고점: {max(jumsu)}")


if __name__ == "__main__":
    main()
