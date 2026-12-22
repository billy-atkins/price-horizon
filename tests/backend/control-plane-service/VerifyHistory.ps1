# @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
# @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Audit log purge
# @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Release activation
# @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Unit refresh
# Run from the repository root. Only the randomly named network-isolated fixture is stopped.
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path .).Path
$archive = Join-Path $root ('artifacts/history-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $archive | Out-Null
git archive --format zip --output "$archive/baseline.zip" a4dbff0e6b0d46d0302f7c9cc0609a79cd14a3a6 app-host/Program.cs app-host/postgres backend
if ($LASTEXITCODE) { throw 'The pre-migration revision is required locally.' }
Expand-Archive -LiteralPath "$archive/baseline.zip" -DestinationPath $archive

function Wait-HistoryDatabase {
    foreach ($attempt in 1..90) {
        docker exec $fixture pg_isready -q -h 127.0.0.1 -U postgres -d pricehorizon
        if (!$LASTEXITCODE) { return }
        Start-Sleep -Seconds 1
    }
    throw 'Local database failed to become ready.'
}
function Invoke-HistorySql([string]$Sql) {
    $Sql | docker exec -i $fixture psql -q -U postgres -d pricehorizon -v ON_ERROR_STOP=1
    if ($LASTEXITCODE) { throw 'History verification failed.' }
}

foreach ($checkout in @($root,$archive)) {
    $fixture = 'ph-history-' + [guid]::NewGuid().ToString('N')
    $options = @('run','--rm','-d','--network','none','--name',$fixture,'-e','POSTGRES_DB=pricehorizon')
    foreach ($key in @('POSTGRES_PASSWORD','CONTROL_DB_PASSWORD','MATERIALIZATION_DB_PASSWORD','DEMO_VECTOR_PASSWORD',
        'OTHER_VECTOR_PASSWORD','QUERY_DB_PASSWORD','INTAKE_DB_PASSWORD')) {
        $options += @('-e',($key+'='+[guid]::NewGuid().ToString('N')))
    }
    foreach ($line in (Get-Content "$checkout/app-host/Program.cs")) {
        if ($line -match 'WithBindMount\("([^"]+\.sql)", "([^"]+)"') {
            $path = (Resolve-Path (Join-Path "$checkout/app-host" $Matches[1])).Path
            $options += @('-v',($path+':'+$Matches[2]+':ro'))
        }
    }
    docker @options pgvector/pgvector:0.8.7-pg19
    if ($LASTEXITCODE) { throw 'Could not create isolated database.' }
    try {
        Wait-HistoryDatabase
        if ($checkout -eq $archive) {
            Invoke-HistorySql "INSERT INTO query_intake.question_audit(issuer,subject,outcome) VALUES('fixture','legacy','query_denied');"
        }
        $migration = Get-Content -Raw -Encoding UTF8 backend/control-plane-service/operations.sql
        Invoke-HistorySql "BEGIN; $migration COMMIT;"
        docker restart $fixture
        if ($LASTEXITCODE) { throw 'Restart failed.' }
        Wait-HistoryDatabase
        Invoke-HistorySql "BEGIN; $migration COMMIT;"
        if ($checkout -eq $archive) {
            Invoke-HistorySql @'
DO $$ BEGIN
    ASSERT (SELECT count(*) FROM control_plane.history WHERE actor_subject='legacy')=1;
    ASSERT (SELECT evidence->>'originalWriterUnknown'='true' FROM control_plane.history WHERE actor_subject='legacy');
END $$;
'@
        } else {
            Invoke-HistorySql 'DO $$ BEGIN ASSERT (SELECT count(*) FROM control_plane.history WHERE origin=''setup'')=1; END $$;'
        }
        Invoke-HistorySql (Get-Content -Raw -Encoding UTF8 "$PSScriptRoot/OperationalHistory.sql")
    } finally {
        docker stop $fixture
    }
}
