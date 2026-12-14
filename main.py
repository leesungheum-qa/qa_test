"""성적 계산기 실행 진입점."""
from score_app.calculator import summarize
from score_app.grade import to_grade

SAMPLE_SCORES = {
    "국어": 98,
    "수학": 85,
    "영어": 88,
    "사회": 83,
    "과학": 67,
}


def main() -> None:
    result = summarize(SAMPLE_SCORES)
    grade = to_grade(result["average"])
    best_subject, best = result["max"]
    worst_subject, worst = result["min"]
    print(
        f"평균: {result['average']} / 최고: {best} ({best_subject}) "
        f"/ 최저: {worst} ({worst_subject}) / 학점: {grade}"
    )


if __name__ == "__main__":
    main()
