"""과목 점수 집계 모듈."""

ROUND_DIGITS = 1  # 평균은 소수 첫째 자리까지 반올림
MIN_SCORE = 0
MAX_SCORE = 100


def validate(scores: dict[str, int]) -> None:
    """점수가 비어 있거나 0~100을 벗어나면 ValueError."""
    if not scores:
        raise ValueError("점수가 없습니다.")
    for subject, score in scores.items():
        if not MIN_SCORE <= score <= MAX_SCORE:
            raise ValueError(f"{subject} 점수({score})가 범위를 벗어났습니다.")


def summarize(scores: dict[str, int]) -> dict:
    """평균 · 최고점 · 최저점을 계산한다."""
    validate(scores)
    average = round(sum(scores.values()) / len(scores), ROUND_DIGITS)
    best = max(scores.items(), key=lambda item: item[1])
    worst = min(scores.items(), key=lambda item: item[1])
    return {"average": average, "max": best, "min": worst}
