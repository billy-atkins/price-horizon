-- Synthetic local intake records for the browser sign-in.
\getenv intake_password INTAKE_DB_PASSWORD
CREATE ROLE intake_query LOGIN PASSWORD :'intake_password';
GRANT USAGE ON SCHEMA control_plane, query_intake TO intake_query;
GRANT SELECT ON control_plane.business_unit, control_plane.unit_claim_mapping, query_intake.glossary TO intake_query;
GRANT INSERT (issuer,subject,business_unit_id,outcome) ON query_intake.question_audit TO intake_query;
GRANT SELECT ON query_intake.committed_live_forecast TO intake_query;
INSERT INTO query_intake.glossary (business_unit_id, entities)
SELECT id, ARRAY['Brand A','Competitor Brand','Texas'] FROM control_plane.business_unit
WHERE code IN ('demo-unit','other-unit');
INSERT INTO control_plane.unit_claim_mapping
    (claim_value,role,business_unit_id,created_by_issuer,created_by_subject,updated_by_issuer,updated_by_subject)
SELECT 'local-intake-readers','query_user',id,'local-installation','system','local-installation','system'
FROM control_plane.business_unit WHERE code IN ('demo-unit','other-unit');
