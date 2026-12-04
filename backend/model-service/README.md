# Run the local Model Service

Start Docker Desktop with Linux containers. With the .NET SDK pinned in
`global.json`, run these PowerShell commands from the repository root.
Prepare the local service images on the Docker engine that Aspire uses.
Repeat the build after changing the service or its fixtures.

```powershell
docker build -t pricehorizon/model-service backend/model-service
dotnet publish backend/materialization-service -t:PublishContainer -p:ContainerRepository=pricehorizon/materialization
dotnet publish backend/query-service -t:PublishContainer -p:ContainerRepository=pricehorizon/query
dotnet publish backend/control-plane-service -t:PublishContainer -p:ContainerRepository=pricehorizon/control-plane
$secret = [Convert]::ToHexString([Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
${env:Parameters__workload-secret} = $secret
$hostProcess = Start-Process dotnet -ArgumentList 'run','--project','app-host' -PassThru
```

The default readiness URL is `http://localhost:18481/ready`. Once readiness returns HTTP 200, use the same PowerShell window to call the service.

```powershell
$identity = 'http://localhost:18480/realms/pricehorizon'
$token = Invoke-RestMethod "$identity/protocol/openid-connect/token" -Method Post -Body @{
    grant_type = 'client_credentials'
    client_id = 'local-model-caller'
    client_secret = $secret
    scope = 'inference.invoke'
}
$headers = @{ Authorization = "Bearer $($token.access_token)" }
$pair = (Get-Content backend/model-service/fixtures/local-inference.json -Raw | ConvertFrom-Json)[0]
Invoke-RestMethod 'http://localhost:18481/inferences' -Method Post -Headers $headers -ContentType 'application/json' -Body ($pair.request | ConvertTo-Json -Depth 100)
```

Run `dotnet test PriceHorizon.slnx --filter "Category!=golden-question"` from `backend` for an automated
exercise of the same flow, including missing credentials, missing permission,
malformed JSON and an unmatched version. Run `uv run --frozen pytest` from
`backend/model-service` to check all 50 fixture pairs and readiness failures.
