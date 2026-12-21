-- @app-spec specs/application/product/tenant-administration/review-queues.md § Review Queues
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Review Queue Item
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/database-table-style-guide.md § Keys and relationships
-- @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Source geography review
CREATE TABLE source_review (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    resource_id uuid NOT NULL UNIQUE DEFAULT gen_random_uuid(),
    unit_code text NOT NULL,
    kind text NOT NULL CHECK (kind IN ('product','geography','extraction')),
    evidence_key text NOT NULL,
    evidence jsonb NOT NULL,
    state text NOT NULL DEFAULT 'flagged' CHECK (state IN ('flagged','under_review','resolved','dismissed')),
    decision jsonb,
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL DEFAULT 'local-installation',
    created_by_subject text NOT NULL DEFAULT 'materialization',
    updated_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    updated_by_issuer text NOT NULL DEFAULT 'local-installation',
    updated_by_subject text NOT NULL DEFAULT 'materialization',
    UNIQUE(unit_code,kind,evidence_key)
);
GRANT SELECT, UPDATE(state,decision,updated_at,updated_by_issuer,updated_by_subject)
    ON source_review TO control_plane_reader;

-- @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Product and Geography Match
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/database-table-style-guide.md § Keys and relationships
-- @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation
-- @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Currency normalization
CREATE TABLE source_mapping (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    unit_code text NOT NULL,
    lookup text NOT NULL,
    market text NOT NULL,
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL,
    created_by_subject text NOT NULL,
    UNIQUE(unit_code,lookup)
);
GRANT SELECT, INSERT ON source_mapping TO control_plane_reader;

-- @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Product and Geography Match
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation
-- @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Currency normalization
CREATE TABLE source_record (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    unit_code text NOT NULL,
    kind text NOT NULL,
    evidence_key text NOT NULL,
    payload jsonb NOT NULL,
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL DEFAULT 'local-installation',
    created_by_subject text NOT NULL DEFAULT 'materialization',
    UNIQUE(unit_code,kind,evidence_key)
);

-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/database-table-style-guide.md § Keys and relationships
-- @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
-- @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Live forecast inputs
CREATE TABLE prepared_grid (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    unit_code text NOT NULL,
    grid jsonb NOT NULL,
    lineage jsonb NOT NULL,
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL DEFAULT 'local-installation',
    created_by_subject text NOT NULL DEFAULT 'materialization'
);
CREATE INDEX prepared_grid_lookup ON prepared_grid USING hash(grid);

CREATE TABLE publication_source (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    publication_id bigint NOT NULL REFERENCES forecast_publication(id),
    grid_id bigint NOT NULL REFERENCES prepared_grid(id),
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL DEFAULT 'local-installation',
    created_by_subject text NOT NULL DEFAULT 'materialization',
    UNIQUE(publication_id,grid_id)
);

-- @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management § Geography registration
-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane
-- @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Source geography review
CREATE VIEW source_geography_evidence WITH (security_barrier=true) AS
SELECT unit_code, payload->>'lookup' AS lookup, payload->>'target' AS target, payload->'canonical' AS canonical
FROM source_record WHERE kind='geography-evidence';
GRANT SELECT ON source_geography_evidence TO control_plane_reader;
