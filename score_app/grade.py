"""평균 점수를 학점으로 바꾸는 규칙."""

GRADE_CUTS = [(90, "A"), (80, "B"), (70, "C"), (60, "D")]


def to_grade(average: float) -> str:
    for cut, grade in GRADE_CUTS:
        if average >= cut:
            return grade
    return "F"
