using Microsoft.Extensions.Configuration;
using System.Diagnostics;
using PriceHorizon.Query;
using System.Net.Http.Json;
using System.Text.Json;
using Xunit;

// @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Application Log
// @app-spec specs/application/product/platform-and-compliance-operations/versioned-upgrades.md § Versioned Upgrades
// @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Release activation
public sealed class ReleaseInterpreter
{
    [Theory]
    [InlineData("local-v2", 1)]
    [InlineData("unavailable", 3)]
    public async Task CommittedPinOverridesStartupAndCannotSilentlyFallback(string pin, int attempts)
    {
        var run = Guid.NewGuid().ToString();
        var observed = new List<(int Attempt, ActivityStatusCode Status)>();
        using var listener = new ActivityListener
        {
            ShouldListenTo = source => source.Name == "PriceHorizon.Operations",
            Sample = (ref ActivityCreationOptions<ActivityContext> options) => ActivitySamplingResult.AllData,
            ActivityStopped = activity =>
            {
                if (activity.OperationName == "interpret" && activity.GetTagItem("run") as string == run)
                    observed.Add(((int)activity.GetTagItem("attempt")!, activity.Status));
            }
        };
        ActivitySource.AddActivityListener(listener);
        var handler = new Models();
        var startup = new ConfigurationBuilder().AddInMemoryCollection(new Dictionary<string, string?> { ["INTERPRETER_MODEL"] = "startup" }).Build();
        using var client = new HttpClient(handler) { BaseAddress = new Uri("http://localhost") };
        var interpreter = new QuestionInterpreter(client, startup);
        var result = await interpreter.InterpretAsync("Which price?", [new("unit", "Local", ["Brand A"], [])], CancellationToken.None, run: run, pinned: pin);
        Assert.Equal(Enumerable.Range(1, attempts), observed.Select(entry => entry.Attempt));
        Assert.All(observed, entry => Assert.Equal(attempts == 1 ? ActivityStatusCode.Ok : ActivityStatusCode.Error, entry.Status));
        Assert.Equal(attempts, handler.ModelsAsked.Count);
        Assert.All(handler.ModelsAsked, name => Assert.Equal(pin, name));
        Assert.Equal(attempts == 1, result != null);
    }

    private sealed class Models : HttpMessageHandler
    {
        public List<string> ModelsAsked { get; } = [];
        protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken ct)
        {
            var body = await request.Content!.ReadFromJsonAsync<JsonElement>(ct);
            ModelsAsked.Add(body.GetProperty("model").GetString()!);
            return new(System.Net.HttpStatusCode.OK)
            {
                Content = JsonContent.Create(new
                {
                    model = "local-v2",
                    message = new { content = """{"measures":[],"entities":["Brand A"],"tactical":false,"strategic":false}""" }
                })
            };
        }
    }
}
