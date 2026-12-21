-- @app-spec specs/application/product/tenant-administration/data-source-connections.md § Data Source Connections
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
CREATE TABLE scantrack_receipt (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    unit_code text NOT NULL,
    binding text NOT NULL,
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL DEFAULT 'local-installation',
    created_by_subject text NOT NULL DEFAULT 'materialization',
    UNIQUE(unit_code,binding)
);
