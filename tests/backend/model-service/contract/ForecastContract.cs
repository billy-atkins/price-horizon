using System.Net;
using System.Net.Http.Headers;
using System.Net.Http.Json;
using System.Security.Cryptography;
using System.Text;
using System.Text.Json.Nodes;
using Aspire.Hosting.Testing;
using Xunit;

public sealed class ForecastContract
{
    // @app-spec specs/application/technical/environments.md § Environments § Local
    // @app-spec specs/application/technical/project-structure.md § Project Structure § Contract Verification
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
    [Fact]
    public async Task EngineerCanExerciseInferenceWithALocalWorkloadCredential()
    {
        using var deadline = new CancellationTokenSource(TimeSpan.FromMinutes(3));
        var ct = deadline.Token;
        var secret = Convert.ToHexString(RandomNumberGenerator.GetBytes(32));
        var builder = await DistributedApplicationTestingBuilder.CreateAsync<ForecastAppHost>(
            [$"--Parameters:workload-secret={secret}"], ct);
        await using var app = await builder.BuildAsync(ct);
        await app.StartAsync(ct);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("model-service", ct);

        using var identity = app.CreateHttpClient("identity");
        using var model = app.CreateHttpClient("model-service");
        var fixtures = JsonNode.Parse(await File.ReadAllTextAsync(
            Path.Combine(AppContext.BaseDirectory, "local-inference.json"), ct))!.AsArray();
        var fixture = fixtures.Single(pair => (string?)pair!["request"]!["model"] == "list-price"
            && (string?)pair["request"]!["version"] == "v2")!;
        var request = fixture["request"]!.DeepClone();

        using var missingToken = await model.PostAsJsonAsync("/inferences", request, ct);
        Assert.Equal(HttpStatusCode.Unauthorized, missingToken.StatusCode);

        async Task SignIn(string scope)
        {
            var fields = new Dictionary<string, string>
            {
                ["grant_type"] = "client_credentials",
                ["client_id"] = "local-model-caller",
                ["client_secret"] = secret
            };
            if (scope.Length > 0) fields["scope"] = scope;
            using var form = new FormUrlEncodedContent(fields);
            using var response = await identity.PostAsync(
                "/realms/pricehorizon/protocol/openid-connect/token", form, ct);
            if (!response.IsSuccessStatusCode)
                Assert.Fail(await response.Content.ReadAsStringAsync(ct));
            var json = JsonNode.Parse(await response.Content.ReadAsStringAsync(ct))!;
            model.DefaultRequestHeaders.Authorization =
                new AuthenticationHeaderValue("Bearer", json["access_token"]!.GetValue<string>());
        }

        await SignIn("");
        using var denied = await model.PostAsJsonAsync("/inferences", request, ct);
        Assert.Equal(HttpStatusCode.Forbidden, denied.StatusCode);

        await SignIn("inference.invoke");
        using var match = await model.PostAsJsonAsync("/inferences", request, ct);
        match.EnsureSuccessStatusCode();
        Assert.True(JsonNode.DeepEquals(fixture["response"],
            JsonNode.Parse(await match.Content.ReadAsStringAsync(ct))));
        foreach (var (version, point) in new[] { ("v1", 10.5m), ("v2", 11.5m) })
        {
            request["version"] = version;
            using var selected = await model.PostAsJsonAsync("/inferences", request, ct);
            selected.EnsureSuccessStatusCode();
            var result = JsonNode.Parse(await selected.Content.ReadAsStringAsync(ct))!;
            Assert.Equal("list-price", (string?)result["model"]);
            Assert.Equal(version, (string?)result["version"]);
            Assert.Equal(point, (decimal)result["outputs"]!["point"]!);
        }

        using var invalid = new StringContent("{", Encoding.UTF8, "application/json");
        using var malformed = await model.PostAsync("/inferences", invalid, ct);
        Assert.Equal(HttpStatusCode.BadRequest, malformed.StatusCode);
        request["version"] = "absent";
        using var miss = await model.PostAsJsonAsync("/inferences", request, ct);
        Assert.Equal(HttpStatusCode.UnprocessableEntity, miss.StatusCode);
        var problem = JsonNode.Parse(await miss.Content.ReadAsStringAsync(ct))!;
        Assert.Equal("missing-inference-fixture", (string?)problem["code"]);
        Assert.Equal("absent", (string?)problem["version"]);
        Assert.Equal((string?)request["model"], (string?)problem["model"]);
        Assert.False(string.IsNullOrEmpty((string?)problem["inputKey"]));
        Assert.Equal(miss.Headers.GetValues("X-Request-ID").Single(), (string?)problem["requestId"]);
    }
}
