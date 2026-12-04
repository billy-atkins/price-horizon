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
