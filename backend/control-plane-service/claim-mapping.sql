CREATE SCHEMA control_plane;
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Reference and Master Data § Business Unit
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
CREATE TABLE control_plane.business_unit (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    resource_id uuid NOT NULL UNIQUE DEFAULT gen_random_uuid(),
    code text NOT NULL UNIQUE,
    name text NOT NULL,
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL,
    created_by_subject text NOT NULL,
    updated_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    updated_by_issuer text NOT NULL,
    updated_by_subject text NOT NULL
);
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Reference and Master Data § IdP Claim Mapping
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
CREATE TABLE control_plane.unit_claim_mapping (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    resource_id uuid NOT NULL UNIQUE DEFAULT gen_random_uuid(),
    claim_value text NOT NULL,
    role text NOT NULL,
    business_unit_id integer REFERENCES control_plane.business_unit(id),
    installation_permission text,
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL,
    created_by_subject text NOT NULL,
    updated_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    updated_by_issuer text NOT NULL,
    updated_by_subject text NOT NULL,
    UNIQUE (claim_value, role, business_unit_id)
);
