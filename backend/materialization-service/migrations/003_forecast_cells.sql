-- @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
ALTER TABLE forecast_bundle ADD COLUMN competitor text, ADD COLUMN brand text, ADD COLUMN market text;

UPDATE forecast_bundle b
SET competitor = p.manifest->'grid'->>'Competitor',
    brand = p.manifest->'grid'->>'Brand',
    market = p.manifest->'grid'->>'Market'
FROM forecast_publication p
WHERE p.id = b.publication_id;

ALTER TABLE forecast_bundle
    ALTER COLUMN competitor SET NOT NULL,
    ALTER COLUMN brand SET NOT NULL,
    ALTER COLUMN market SET NOT NULL,
    DROP CONSTRAINT forecast_bundle_publication_id_horizon_key,
    ADD UNIQUE (publication_id, competitor, brand, market, horizon);

CREATE OR REPLACE VIEW published_forecasts AS
SELECT u.unit_code AS unit_id, p.resource_id AS publication_id, b.resource_id AS forecast_id,
       b.horizon, b.computed_via, p.manifest, b.result, b.created_at, b.created_by_issuer, b.created_by_subject,
       b.competitor, b.brand, b.market
FROM forecast_publication p
JOIN publication_unit u ON u.id=p.unit_id
JOIN forecast_bundle b ON b.publication_id=p.id
WHERE p.published;

CREATE OR REPLACE VIEW current_forecasts AS
SELECT f.* FROM published_forecasts f
JOIN publication_unit u ON u.unit_code=f.unit_id
JOIN forecast_publication p ON p.id=u.current_publication AND p.resource_id=f.publication_id;

CREATE VIEW required_forecast_cells AS
SELECT p.id AS publication_id, g->>'Competitor' AS competitor, g->>'Brand' AS brand,
       g->>'Market' AS market, h::integer AS horizon
FROM forecast_publication p
CROSS JOIN LATERAL jsonb_array_elements(COALESCE(p.manifest->'grids',
    jsonb_build_array(p.manifest->'grid'))) AS grids(g)
CROSS JOIN LATERAL jsonb_array_elements_text(p.manifest->'horizons') AS horizons(h);
