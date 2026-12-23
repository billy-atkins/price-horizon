-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries § Operation replay
-- @app-spec specs/application/technical/secrets-management.md § Secrets management
CREATE TABLE IF NOT EXISTS control_plane.unit_change (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    revision uuid NOT NULL UNIQUE,
    business_unit_id integer NOT NULL REFERENCES control_plane.business_unit(id),
    operation uuid NOT NULL,
    actor_issuer text NOT NULL, actor_subject text NOT NULL,
    category text NOT NULL,
    request jsonb NOT NULL,
    actor_role text NOT NULL DEFAULT 'control_plane_admin',
    changed_field text NOT NULL, previous_value jsonb, new_value jsonb,
    snapshot jsonb,
    created_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    created_by_issuer text NOT NULL, created_by_subject text NOT NULL,
    UNIQUE (actor_issuer, actor_subject, business_unit_id, category, operation)
);
CREATE UNIQUE INDEX IF NOT EXISTS unique_registration ON control_plane.unit_change
    (actor_issuer,actor_subject,operation) WHERE category='register';
CREATE INDEX IF NOT EXISTS unit_history ON control_plane.unit_change(business_unit_id,id DESC);
GRANT SELECT, INSERT ON control_plane.unit_change TO control_plane_reader;
GRANT INSERT ON control_plane.business_unit TO control_plane_reader;

-- @app-spec specs/application/product/tenant-administration/application-log-control.md § Application Log Control
-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path § Temporary business-unit logging
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
CREATE TABLE IF NOT EXISTS control_plane.log_policy (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    business_unit_id integer REFERENCES control_plane.business_unit(id),
    threshold text NOT NULL CHECK (threshold IN ('trace','debug','info','warn','error')),
    until_utc timestamptz,
    created_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    created_by_issuer text NOT NULL, created_by_subject text NOT NULL
);
CREATE OR REPLACE VIEW control_plane.unit_configuration AS
SELECT DISTINCT ON (u.code) u.code, c.revision, c.snapshot AS config
FROM control_plane.unit_change c JOIN control_plane.business_unit u ON u.id=c.business_unit_id
WHERE c.category <> 'review' ORDER BY u.code,c.id DESC;

CREATE OR REPLACE VIEW control_plane.unit_logging AS
SELECT u.code, COALESCE(
    (SELECT threshold FROM control_plane.log_policy p WHERE p.business_unit_id=u.id
     AND (p.until_utc IS NULL OR p.until_utc>clock_timestamp()) ORDER BY p.id DESC LIMIT 1),
    CASE WHEN (c.config->>'expires')::timestamptz > clock_timestamp() THEN c.config->>'detail' END,
    (SELECT threshold FROM control_plane.log_policy WHERE business_unit_id IS NULL
     AND (until_utc IS NULL OR until_utc>clock_timestamp()) ORDER BY id DESC LIMIT 1),'info') AS threshold
FROM control_plane.business_unit u LEFT JOIN control_plane.unit_configuration c ON c.code=u.code;
GRANT SELECT ON control_plane.unit_configuration TO control_plane_reader;
GRANT SELECT ON control_plane.unit_logging TO control_plane_reader,intake_query;
GRANT USAGE ON SCHEMA control_plane TO materialization;
GRANT SELECT ON control_plane.unit_configuration, control_plane.unit_logging TO materialization;

-- @app-spec specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings
-- @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management
GRANT USAGE ON SCHEMA query_intake TO control_plane_reader;
GRANT SELECT, INSERT ON query_intake.unit_settings TO control_plane_reader;
GRANT SELECT, INSERT, UPDATE(measures,entities) ON query_intake.glossary TO control_plane_reader;
GRANT SELECT ON query_intake.current_settings TO control_plane_reader;

-- @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management
CREATE OR REPLACE VIEW control_plane.competitor_names AS
SELECT code, config->'names' AS names FROM control_plane.unit_configuration;
GRANT SELECT ON control_plane.competitor_names TO intake_query;
