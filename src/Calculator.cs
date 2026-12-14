namespace ScoreApp;

/// <summary>과목 점수 집계</summary>
public static class Calculator
{
    public const int RoundDigits = 1;   // 평균은 소수 첫째 자리까지 반올림
    public const int MinScore = 0;
    public const int MaxScore = 100;

    public record SubjectScore(string Subject, int Score);
    public record Summary(double Average, SubjectScore Best, SubjectScore Worst);

    /// <summary>점수가 비어 있거나 0~100을 벗어나면 ArgumentException</summary>
    public static void Validate(IReadOnlyDictionary<string, int> scores)
    {
        if (scores.Count == 0)
            throw new ArgumentException("점수가 없습니다.");

        foreach (var (subject, score) in scores)
        {
            if (score < MinScore || score > MaxScore)
                throw new ArgumentException($"{subject} 점수({score})가 범위를 벗어났습니다.");
        }
    }

    public static Summary Summarize(IReadOnlyDictionary<string, int> scores)
    {
        Validate(scores);

        var average = Math.Round(scores.Values.Average(), RoundDigits, MidpointRounding.AwayFromZero);
        var best = scores.MaxBy(kv => kv.Value);
        var worst = scores.MinBy(kv => kv.Value);

        return new Summary(
            average,
            new SubjectScore(best.Key, best.Value),
            new SubjectScore(worst.Key, worst.Value));
    }
}
