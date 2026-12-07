-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/model-registry.md § Model registry
CREATE TABLE model_lead_time_declaration (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    model_name text NOT NULL,
    model_version text NOT NULL,
    supported_keys text[],
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL,
    created_by_subject text NOT NULL,
    updated_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    updated_by_issuer text NOT NULL,
    updated_by_subject text NOT NULL,
    UNIQUE (model_name, model_version)
);

-- Released manifests store calendar months. NULL in the table is reserved
-- for a pin with contradictory readable declarations in retained history.
WITH candidates AS (
    SELECT p.id, p.created_by_issuer, p.created_by_subject, m.name,
           p.manifest->'grid'->'Models'->>m.pin AS version,
           p.manifest->'grid'->'Support'->m.name AS declaration
    FROM forecast_publication p
    CROSS JOIN (VALUES ('list-price','ListPrice'), ('promotion-depth','PromotionDepth')) m(name,pin)
), legacy AS (
    SELECT c.*, ARRAY(
        SELECT DISTINCT ('M' || (v::numeric)::integer::text) COLLATE "C" AS key
        FROM jsonb_array_elements(c.declaration->'MonthHorizons') v
        ORDER BY key
    ) AS keys
    FROM candidates c
    WHERE c.version <> '' AND c.declaration->>'Version' = c.version
      AND jsonb_typeof(c.declaration->'MonthHorizons') = 'array'
      AND NOT EXISTS (
          SELECT FROM jsonb_array_elements(CASE WHEN jsonb_typeof(c.declaration->'MonthHorizons')='array'
              THEN c.declaration->'MonthHorizons' ELSE '[]'::jsonb END) v
          WHERE NOT CASE WHEN jsonb_typeof(v)='number'
              THEN v::numeric BETWEEN 1 AND 2147483647 AND trunc(v::numeric)=v::numeric ELSE false END
      )
)
INSERT INTO model_lead_time_declaration
    (model_name, model_version, supported_keys, created_by_issuer, created_by_subject, updated_by_issuer, updated_by_subject)
SELECT name, version, CASE WHEN count(DISTINCT keys)=1 THEN min(keys) END,
       (array_agg(created_by_issuer ORDER BY id))[1], (array_agg(created_by_subject ORDER BY id))[1],
       (array_agg(created_by_issuer ORDER BY id))[1], (array_agg(created_by_subject ORDER BY id))[1]
FROM legacy GROUP BY name, version;

CREATE VIEW conflicted_publication_models AS
SELECT p.id AS publication_id, d.model_name
FROM forecast_publication p
JOIN model_lead_time_declaration d ON d.supported_keys IS NULL AND d.model_version = CASE d.model_name
    WHEN 'list-price' THEN p.manifest->'grid'->'Models'->>'ListPrice'
    WHEN 'promotion-depth' THEN p.manifest->'grid'->'Models'->>'PromotionDepth' END;

CREATE OR REPLACE VIEW current_forecast_publications AS
SELECT u.unit_code AS unit_id, p.resource_id AS publication_id, p.manifest,
       ARRAY(SELECT c.model_name FROM conflicted_publication_models c
             WHERE c.publication_id=p.id ORDER BY c.model_name) AS conflicting_models
FROM publication_unit u JOIN forecast_publication p ON p.unit_id=u.id AND p.id=u.current_publication
WHERE p.published;
