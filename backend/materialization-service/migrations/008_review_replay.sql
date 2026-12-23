-- @app-spec specs/application/product/tenant-administration/review-queues.md § Review Queues
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
CREATE TABLE retained_delivery (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    unit_code text NOT NULL,
    grids jsonb NOT NULL,
    batches jsonb NOT NULL,
    decisions jsonb NOT NULL,
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL DEFAULT 'local-installation',
    created_by_subject text NOT NULL DEFAULT 'materialization'
);
CREATE INDEX retained_unit ON retained_delivery(unit_code, id DESC);

-- @app-spec specs/application/product/tenant-administration/review-queues.md § Review Queues
-- @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation
CREATE VIEW review_catalog WITH (security_barrier=true) AS
SELECT unit_code, evidence_key, payload FROM source_record WHERE kind='catalog';
GRANT SELECT ON review_catalog TO control_plane_reader;
