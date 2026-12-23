\getenv control_password CONTROL_DB_PASSWORD
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Reference and Master Data § IdP Claim Mapping
CREATE ROLE control_plane_reader LOGIN PASSWORD :'control_password';
GRANT USAGE ON SCHEMA control_plane TO control_plane_reader;
GRANT SELECT ON control_plane.unit_claim_mapping, control_plane.business_unit TO control_plane_reader;
INSERT INTO control_plane.business_unit
    (code, name, created_by_issuer, created_by_subject, updated_by_issuer, updated_by_subject)
VALUES ('demo-unit', 'Demo unit', 'local-installation', 'system', 'local-installation', 'system'),
       ('other-unit', 'Other unit', 'local-installation', 'system', 'local-installation', 'system');
INSERT INTO control_plane.unit_claim_mapping
    (claim_value, role, business_unit_id, created_by_issuer, created_by_subject, updated_by_issuer, updated_by_subject)
SELECT grants.claim_value, grants.role, u.id, 'local-installation', 'system', 'local-installation', 'system'
FROM (VALUES ('local-forecast-admins', 'control_plane_admin', 'demo-unit'),
             ('local-forecast-readers', 'query_user', 'other-unit')) AS grants(claim_value, role, code)
JOIN control_plane.business_unit u ON u.code=grants.code;

-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane
-- @app-spec specs/application/technical/identity-and-access.md § Platform admin access
INSERT INTO control_plane.support_permission(enabled,generation,operator_group)
VALUES (false, 12, 'local-platform-operators');
INSERT INTO control_plane.installed_versions(application_version,models)
VALUES ('local-query-1', '{"list-price":"v1","promotion-depth":"v1","elasticity":"v2","competitor-price-response":"v1","volume":"v1","margin":"v1","share-response":"v1"}'::jsonb);
BEGIN;
\i /opt/identity.sql
COMMIT;
GRANT SELECT ON control_plane.support_permission, control_plane.installed_versions TO control_plane_reader;
GRANT SELECT, INSERT ON control_plane.support_session TO control_plane_reader;
GRANT INSERT, SELECT (id, generation) ON control_plane.support_audit TO control_plane_reader;

-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes
-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § Routing revision history
-- Only a newly initialized installation has positive evidence of first use.
INSERT INTO control_plane.routing_source DEFAULT VALUES;
INSERT INTO control_plane.routing_checkpoint(revision, routes) VALUES (0, '[]');
INSERT INTO control_plane.routing_progress(acknowledged, first_use) VALUES (0, true);

-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
CREATE TABLE control_plane.initial_setup AS SELECT clock_timestamp() AS installed_at, session_user::text AS principal;
