-- @app-spec specs/application/technical/data-model.md § Core Data Model § Vector Database Schema § Driver Signal
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/database-table-style-guide.md § Keys and relationships
-- @app-spec specs/application/technical/materialization-service/driver-signal-extraction.md § Vector and semantic mapping, with structured extraction
-- @app-spec specs/application/technical/model-registry.md § Model registry
CREATE TABLE source_signal (
    id bigint GENERATED ALWAYS AS IDENTITY,
    unit_code text NOT NULL,
    reference text NOT NULL,
    payload jsonb NOT NULL,
    chunk text NOT NULL,
    embedding vector NOT NULL,
    embedding_model text NOT NULL,
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL DEFAULT 'local-installation',
    created_by_subject text NOT NULL DEFAULT 'materialization',
    PRIMARY KEY(unit_code,id),
    UNIQUE(unit_code,reference),
    CHECK (unit_code = payload->>'BusinessUnit' AND reference = payload->>'Reference')
) PARTITION BY LIST(unit_code);

-- Each installed unit has its own physical namespace. Readers can only reach
-- published rows through the restricted view below.
DO $$
DECLARE unit text;
BEGIN
    FOR unit IN SELECT code FROM query_intake.source_units LOOP
        EXECUTE format('CREATE TABLE %I PARTITION OF source_signal FOR VALUES IN (%L)',
            'source_signal_' || unit, unit);
    END LOOP;
END $$;

GRANT SELECT (unit_code,reference,payload) ON source_signal TO control_plane_reader;

-- @app-spec specs/application/technical/data-model.md § Core Data Model § Vector Database Schema § Driver Signal
-- @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
-- @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
-- @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Live forecast inputs
CREATE VIEW prepared_inputs WITH (security_barrier=true) AS
SELECT p.resource_id AS publication_id, g.unit_code AS code,
       g.grid->>'Competitor' AS competitor, g.grid->>'Brand' AS brand, g.grid->>'Market' AS market,
       g.grid#>>'{Evidence,PriceBasis}' AS metric, g.grid#>>'{Evidence,Vintage}' AS vintage,
       rows.kind, rows.reference, rows.payload, rows.embedding, rows.embedding_model
FROM publication_source b JOIN forecast_publication p ON p.id=b.publication_id AND p.published
JOIN prepared_grid g ON g.id=b.grid_id
CROSS JOIN LATERAL (
    SELECT 'observations' AS kind, 'series' AS reference,
        (g.grid->'Evidence') - 'Signals' AS payload, NULL::vector AS embedding, NULL::text AS embedding_model
    WHERE current_user='scheduled_query'
    UNION ALL
    SELECT 'term', t->>'Source', t, NULL, NULL
    FROM jsonb_array_elements(coalesce(nullif(g.grid#>'{Evidence,AdjustmentTerms}','null'), '[]')) t
    WHERE current_user='scheduled_query'
    UNION ALL
    SELECT 'signal', s.reference, event, s.embedding, s.embedding_model
    FROM jsonb_array_elements(g.grid#>'{Evidence,Signals}') event
    JOIN source_signal s ON s.unit_code=g.unit_code AND s.reference=event->>'Reference'
    WHERE current_user='vector_' || g.unit_code
    UNION ALL
    SELECT 'bound', NULL, NULL, NULL, NULL
    WHERE current_user='vector_' || g.unit_code
) rows;
GRANT SELECT ON prepared_inputs TO scheduled_query, "vector_demo-unit", "vector_other-unit";
