# Query Service

The scheduled forecast reader is an internal entry point for the question workflow. Call `ScheduledForecastQuery.ReadAsync` with a principal authenticated by that workflow, its resolved unit and cell, and a source of current IdP claim mappings. The reader checks Query user access on each request. A published result carries the publication ID, forecast ID and stored forecast. Other forecast-source cases return to the wider selection stage.

The local HTTP Aspire profile starts the Query worker, Temporal and the producer's PostgreSQL database. Materialization installs the publication views. The worker connects as `scheduled_query`, which can read the published header and cells. Temporal records the captured publication ID before it schedules the cell read, so a retry can still read that publication after its successor becomes current.

Build the local Model Service image as described in the [Model Service setup](../model-service/README.md). From the repository root, publish the Query image and run the consumer contract:

```powershell
dotnet publish backend/query-service -t:PublishContainer -p:ContainerRepository=pricehorizon/query
dotnet test tests/backend/query-service
```

The hosted test signs in a synthetic person through the disposable local realm. The AppHost supplies ephemeral credentials for that person and the test client. Production authentication and the public question API belong to the upstream question workflow.
