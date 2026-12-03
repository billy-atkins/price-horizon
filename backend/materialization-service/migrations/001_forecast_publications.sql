-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/database-table-style-guide.md § Keys and relationships
-- @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
CREATE TABLE publication_unit (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    unit_code text NOT NULL UNIQUE,
    current_publication bigint,
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL,
    created_by_subject text NOT NULL,
    updated_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    updated_by_issuer text NOT NULL,
    updated_by_subject text NOT NULL
);
CREATE TABLE forecast_publication (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    resource_id uuid NOT NULL UNIQUE,
    unit_id bigint NOT NULL REFERENCES publication_unit,
    predecessor bigint,
    manifest jsonb NOT NULL,
    published boolean NOT NULL DEFAULT false,
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL,
    created_by_subject text NOT NULL,
    updated_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    updated_by_issuer text NOT NULL,
    updated_by_subject text NOT NULL,
    UNIQUE (unit_id, id),
    FOREIGN KEY (unit_id, predecessor) REFERENCES forecast_publication(unit_id, id)
);
ALTER TABLE publication_unit ADD FOREIGN KEY (id, current_publication)
    REFERENCES forecast_publication(unit_id, id);
CREATE TABLE forecast_bundle (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    resource_id uuid NOT NULL UNIQUE DEFAULT gen_random_uuid(),
    publication_id bigint NOT NULL REFERENCES forecast_publication,
    computed_via text NOT NULL CHECK (computed_via = 'batch'),
    horizon integer NOT NULL CHECK (horizon IN (1,3,6,12)),
    result jsonb NOT NULL,
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL,
    created_by_subject text NOT NULL,
    UNIQUE (publication_id, horizon)
);
CREATE VIEW published_forecasts AS
SELECT u.unit_code AS unit_id, p.resource_id AS publication_id, b.resource_id AS forecast_id,
       b.horizon, b.computed_via, p.manifest, b.result, b.created_at, b.created_by_issuer, b.created_by_subject
FROM forecast_publication p
JOIN publication_unit u ON u.id=p.unit_id
JOIN forecast_bundle b ON b.publication_id=p.id
WHERE p.published;
CREATE VIEW current_forecasts AS
SELECT f.* FROM published_forecasts f
JOIN publication_unit u ON u.unit_code=f.unit_id
JOIN forecast_publication p ON p.id=u.current_publication AND p.resource_id=f.publication_id;
