using System.Text.Json;

namespace PriceHorizon.Predict;

// @app-spec specs/application/product/platform-and-compliance-operations/deployment-topology.md § Deployment Topology § Frontier Models
// @app-spec specs/application/technical/model-registry.md § Model registry
public sealed class LanguageCall
{
    public string Kind { get; }
    public JsonElement Input { get; }

    private LanguageCall(string kind, object input)
    {
        Kind = kind;
        Input = JsonSerializer.SerializeToElement(input);
    }

    public static LanguageCall Reasoning(string question, IReadOnlyDictionary<string, decimal>? citedValues = null) =>
        new("reasoning", citedValues is null ? new { question } : new { question, citedValues });

    public static LanguageCall Extraction(string document, string[] entityCodes, string[] geographyCodes) =>
        new("extraction", new { document, entityCodes, geographyCodes });

    public static LanguageCall Narration(JsonElement rationale) => new("narration", new
    {
        baseline = rationale.GetProperty("baseline"),
        final = rationale.GetProperty("final"),
        correction = rationale.GetProperty("correction"),
        contributions = rationale.GetProperty("contributions")
    });
}
