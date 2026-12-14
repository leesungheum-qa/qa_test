namespace ScoreApp;

/// <summary>평균 점수를 학점으로 바꾸는 규칙</summary>
public static class GradeRule
{
    // 학점 경계 : A 90 / B 80 / C 70 / D 60
    private static readonly (int Cut, string Grade)[] GradeCuts =
    {
        (90, "A"),
        (80, "B"),
        (70, "C"),
        (60, "D"),
    };

    public static string ToGrade(double average)
    {
        foreach (var (cut, grade) in GradeCuts)
        {
            if (average >= cut)
                return grade;
        }
        return "F";
    }
}
