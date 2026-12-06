using Aspire.Hosting;
using Aspire.Hosting.ApplicationModel;

internal static class MockInterpreter
{
    public static void Install(IDistributedApplicationBuilder builder)
    {
        var resource = builder.Resources.OfType<ContainerResource>().Single(r => r.Name == "question-interpreter");
        builder.CreateResourceBuilder(resource)
            .WithImage("pricehorizon/web", "latest").WithImagePullPolicy(ImagePullPolicy.Never)
            .WithEntrypoint("node").WithArgs("/fixtures/interpreter.mjs")
            .WithBindMount(Path.Combine(AppContext.BaseDirectory, "interpreter.mjs"), "/fixtures/interpreter.mjs", isReadOnly: true);
    }
}
