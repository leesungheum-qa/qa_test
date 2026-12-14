// 성적 계산기 실행 진입점
// 확인 표식: CS-4R1
namespace ScoreApp;

public static class Program
{
    public static void Main()
    {
        var scores = new Dictionary<string, int>
        {
            ["국어"] = 98,
            ["수학"] = 85,
            ["영어"] = 88,
            ["사회"] = 83,
            ["과학"] = 67,
        };

        var summary = Calculator.Summarize(scores);
        var grade = GradeRule.ToGrade(summary.Average);

        Console.WriteLine(
            $"평균: {summary.Average} / 최고: {summary.Best.Score} ({summary.Best.Subject}) " +
            $"/ 최저: {summary.Worst.Score} ({summary.Worst.Subject}) / 학점: {grade}");
    }
}
