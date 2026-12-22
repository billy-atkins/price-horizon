-- Synthetic local intake records for the browser sign-in.
\getenv intake_password INTAKE_DB_PASSWORD
CREATE ROLE intake_query LOGIN PASSWORD :'intake_password';
GRANT USAGE ON SCHEMA control_plane, query_intake TO intake_query;
GRANT SELECT ON control_plane.business_unit, control_plane.unit_claim_mapping, query_intake.glossary TO intake_query;
GRANT INSERT (issuer,subject,business_unit_id,outcome) ON query_intake.question_audit TO intake_query;
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
GRANT SELECT, INSERT ON query_intake.committed_live_forecast, query_intake.forecast_reference,
    query_intake.delivered_answer, query_intake.delivery_receipt TO intake_query;
GRANT INSERT (resource_id,delivered_answer_id), SELECT (resource_id,issuer,subject,business_unit_id,delivered_answer_id)
    ON query_intake.question_audit TO intake_query;
GRANT USAGE ON SCHEMA query_intake TO scheduled_query;
CREATE VIEW query_intake.question_prices AS
SELECT u.code, b.* FROM query_intake.brand_position b JOIN control_plane.business_unit u ON u.id=b.business_unit_id;
-- @app-spec specs/application/technical/secrets-management.md § Secrets management
\getenv demo_vector_password DEMO_VECTOR_PASSWORD
\getenv other_vector_password OTHER_VECTOR_PASSWORD
CREATE ROLE "vector_demo-unit" LOGIN PASSWORD :'demo_vector_password';
CREATE ROLE "vector_other-unit" LOGIN PASSWORD :'other_vector_password';
GRANT USAGE ON SCHEMA query_intake TO "vector_demo-unit","vector_other-unit";

-- @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
-- @app-spec specs/application/technical/secrets-management.md § Secrets management
CREATE VIEW query_intake.live_inputs WITH (security_barrier=true) AS
SELECT u.code, f.* FROM query_intake.forecast_input f JOIN control_plane.business_unit u ON u.id=f.business_unit_id
WHERE (current_user='scheduled_query' AND f.kind <> 'signal')
   OR (current_user='vector_' || u.code AND f.kind='signal');
GRANT SELECT ON query_intake.live_inputs TO "vector_demo-unit","vector_other-unit";
CREATE VIEW query_intake.current_settings AS
SELECT DISTINCT ON (u.code) u.code, s.settings
FROM query_intake.unit_settings s JOIN control_plane.business_unit u ON u.id=s.business_unit_id
ORDER BY u.code, s.id DESC;
GRANT SELECT ON query_intake.current_settings, query_intake.question_prices, query_intake.live_inputs TO scheduled_query;

INSERT INTO query_intake.brand_position
    (business_unit_id,brand,market,product,observed_on,currency,metric,price,source,margin_targets,created_by_issuer,created_by_subject)
SELECT id,'demo-brand','demo-market-1','demo-brand-sku','2026-10-12','USD','effective-price-per-unit',
       10,'demo-own-brand-october',ARRAY[0.25],'local-installation','system'
FROM control_plane.business_unit WHERE code='demo-unit';

INSERT INTO query_intake.forecast_input
    (business_unit_id,competitor,brand,market,metric,vintage,kind,reference,payload,created_by_issuer,created_by_subject)
SELECT id,'demo-competitor','demo-brand','demo-market-1','effective-price-per-unit','demo-2026-10',
       'observations','october-series','{
           "StartingPrice":9, "Rebate":0, "Surcharge":0,
           "ListPrices":[{"period":"2026-09","value":9},{"period":"2026-10","value":10}],
           "Promotions":[{"period":"2026-09","value":0.9},{"period":"2026-10","value":1}],
           "RebateSource":"demo-rebate-terms-2026-10","RebateObservedOn":"2026-10-12",
           "SurchargeSource":"demo-surcharge-terms-2026-10","SurchargeObservedOn":"2026-10-12"
       }','local-installation','system'
FROM control_plane.business_unit WHERE code='demo-unit';

INSERT INTO query_intake.glossary (business_unit_id, entities, measures)
SELECT id, ARRAY['Brand A','Competitor Brand','Texas'],
       '{"price":["effective-price-per-unit"],"effective price":["effective-price-per-unit"],
         "price gap":["price-gap"],"relative price index":["relative-price-index"]}' FROM control_plane.business_unit
WHERE code IN ('demo-unit','other-unit');
INSERT INTO control_plane.unit_claim_mapping
    (claim_value,role,business_unit_id,created_by_issuer,created_by_subject,updated_by_issuer,updated_by_subject)
SELECT 'local-intake-readers','query_user',id,'local-installation','system','local-installation','system'
FROM control_plane.business_unit WHERE code IN ('demo-unit','other-unit');

-- @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
-- @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation
GRANT USAGE ON SCHEMA query_intake TO materialization;
GRANT SELECT ON query_intake.source_units TO materialization;
\i /opt/accuracy.sql
\i /opt/unit-administration.sql
