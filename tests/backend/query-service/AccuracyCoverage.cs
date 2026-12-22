using Microsoft.AspNetCore.Http;
using PriceHorizon.Query;
using Xunit;

public sealed class AccuracyCoverage
{
    // @app-spec specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report § History available for counting
    // @app-spec specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report § Report assembly
    [Theory]
    [InlineData(0, 0, 3, true)]
    [InlineData(10, 1, 2, false)]
    [InlineData(30, 3, 0, false)]
    [InlineData(40, 3, 0, false)]
    public void RetainedActivityUsesTheOriginalHalfOpenQuestionInterval(int offset, int earlier, int certified, bool complete)
    {
        var day = new DateTime(2026, 5, 1, 0, 0, 0, DateTimeKind.Utc);
        var activity = new[] { -1, 0, 10, 20, 30 }.Select(i => new Activity(Guid.NewGuid(), day.AddDays(i), i == 10, null));
        var count = UsageCount.Count(activity, day, day.AddDays(30), day.AddDays(offset));
        Assert.Equal(3, count.Total);
        Assert.Equal(earlier, count.Earlier);
        Assert.Equal(certified, count.Certified);
        Assert.Equal(complete, count.Complete);
        Assert.Equal(day.AddDays(Math.Min(offset, 30)), count.CoveredFrom);
        var confirmed = UsageCount.Count(activity.Where(a => a.Confirmed), day, day.AddDays(30), day.AddDays(15));
        Assert.Equal(1, confirmed.Earlier);
        Assert.Equal(0, confirmed.Certified);
    }

    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Collections
    [Theory]
    [InlineData("?limit=0")]
    [InlineData("?limit=101")]
    [InlineData("?limit=5&limit=10")]
    [InlineData("?from=2025-02-30")]
    [InlineData("?from=2025-02-01&until=2025-02-01")]
    [InlineData("?businessUnit=")]
    [InlineData("?unsupported=yes")]
    public void InvalidSelectionCannotOpenAPage(string parameters)
    {
        var request = new DefaultHttpContext().Request;
        request.QueryString = new QueryString(parameters);
        Assert.Null(AccuracyFilter.Parse(request.Query));
    }
}
