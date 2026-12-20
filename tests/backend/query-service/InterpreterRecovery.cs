using System.Net;
using System.Net.Http.Json;
using System.Text.Json;
using Microsoft.Extensions.Configuration;
using PriceHorizon.Query;
using Xunit;

public sealed class InterpreterRecovery
{
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Open Questions
    [Theory]
    [InlineData(1, 2, true)]
    [InlineData(3, 3, false)]
    public async Task RecoverOrExhaustTheSameQuestion(int failures, int requests, bool recovered)
    {
        var handler = new InterpreterStub(failures);
        using var client = new HttpClient(handler) { BaseAddress = new Uri("http://localhost") };
        var interpreter = new QuestionInterpreter(client, new ConfigurationBuilder().Build());
        const string question = "What is Rival's effective price for Brand A?";
        const string clarification = "Use the Montréal market.";
        var result = await interpreter.InterpretAsync(question, [new("east", "East", ["Brand A"], [])], CancellationToken.None, clarification);
        Assert.Equal(recovered, result is not null);
        Assert.Equal(requests, handler.Bodies.Count);
        using var request = JsonDocument.Parse(Assert.Single(handler.Bodies.Distinct()));
        var userMessage = request.RootElement.GetProperty("messages")[1].GetProperty("content").GetString();
        Assert.Contains(question, userMessage);
        Assert.Contains(clarification, userMessage);
    }

    private sealed class InterpreterStub(int failures) : HttpMessageHandler
    {
        public List<string> Bodies { get; } = [];
        protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken ct)
        {
            Bodies.Add(await request.Content!.ReadAsStringAsync(ct));
            if (Bodies.Count <= failures) return new(HttpStatusCode.ServiceUnavailable);
            return new(HttpStatusCode.OK) { Content = JsonContent.Create(new { message = new { content = """{"measures":[],"entities":["Brand A"],"tactical":false,"strategic":false}""" } }) };
        }
    }
}
