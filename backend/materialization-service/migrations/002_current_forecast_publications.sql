-- @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
CREATE VIEW current_forecast_publications AS
SELECT u.unit_code AS unit_id, p.resource_id AS publication_id, p.manifest
FROM publication_unit u
JOIN forecast_publication p ON p.unit_id = u.id AND p.id = u.current_publication
WHERE p.published;

DO $$
BEGIN
    IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'forecast_reader') THEN
        CREATE ROLE forecast_reader NOLOGIN;
    END IF;
END $$;
GRANT SELECT ON current_forecast_publications, published_forecasts TO forecast_reader;
