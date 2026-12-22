-- @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Realized outcome check
-- Standalone publication installations do not have a Query schema.
CREATE VIEW accuracy_live AS SELECT NULL::uuid AS forecast_id, NULL::jsonb AS pinned_key,
    NULL::jsonb AS result, NULL::timestamptz AS committed_at WHERE false;
DO $$
BEGIN
    IF to_regclass('query_intake.committed_live_forecast') IS NOT NULL THEN
        CREATE OR REPLACE VIEW accuracy_live AS
            SELECT forecast_id,pinned_key,result,committed_at FROM query_intake.committed_live_forecast;
    END IF;
END $$;

-- @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Forecast period
-- @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Realized outcome check
CREATE VIEW accuracy_forecast AS
WITH population AS (
    SELECT f.forecast_id, f.unit_id, f.publication_id, f.competitor, f.brand, f.market,
           p.updated_at AS available_at, 'batch'::text AS origin, f.result, NULL::jsonb AS basis
    FROM published_forecasts f JOIN forecast_publication p ON p.resource_id=f.publication_id
    UNION ALL
    SELECT forecast_id, pinned_key->>'Unit', (pinned_key#>>'{Basis,PublicationId}')::uuid,
           pinned_key->>'Competitor', pinned_key->>'Brand', pinned_key#>>'{Basis,Market}',
           committed_at, 'live', result, pinned_key->'Basis' FROM accuracy_live
), terms AS (
    SELECT f.*, g.member->'Evidence' AS evidence,
           coalesce(f.result->>'Target',f.basis->>'Target')::date AS target
    FROM population f
    LEFT JOIN publication_unit u ON u.unit_code=f.unit_id
    LEFT JOIN forecast_publication p ON p.resource_id=f.publication_id AND p.unit_id=u.id
    LEFT JOIN LATERAL (
        SELECT m AS member FROM jsonb_array_elements(coalesce(p.manifest->'grids',jsonb_build_array(p.manifest->'grid'))) m
        WHERE m->>'Competitor'=f.competitor AND m->>'Brand'=f.brand AND m->>'Market'=f.market
        LIMIT 1
    ) g ON true
)
SELECT t.forecast_id,t.unit_id,t.publication_id,t.competitor,t.brand,t.market,t.available_at,t.origin,t.result,
       t.target, t.evidence->>'Calendar' AS calendar, t.evidence->>'Currency' AS currency,
       t.evidence->>'PriceBasis' AS price_basis,t.evidence->>'Vintage' AS vintage,
       coalesce((t.result->>'WindowStart')::date,(t.basis->>'WindowStart')::date,w.starts,
           CASE WHEN nullif(t.evidence->'MeasurementPeriods','null') IS NULL THEN
               CASE t.evidence->>'Calendar' WHEN 'calendar-day' THEN t.target
                   WHEN 'calendar-month' THEN date_trunc('month',t.target::timestamp)::date END END) AS starts,
       coalesce((t.result->>'WindowEnd')::date,(t.basis->>'WindowEnd')::date,w.ends,
           CASE WHEN nullif(t.evidence->'MeasurementPeriods','null') IS NULL THEN
               CASE t.evidence->>'Calendar' WHEN 'calendar-day' THEN t.target+1
                   WHEN 'calendar-month' THEN (date_trunc('month',t.target::timestamp)+interval '1 month')::date END END) AS ends
FROM terms t
LEFT JOIN LATERAL (
    SELECT min((period->>'Start')::date) AS starts, min((period->>'End')::date) AS ends
    FROM jsonb_array_elements(coalesce(nullif(t.evidence->'MeasurementPeriods','null'), '[]')) period
    WHERE period->>'Basis'=t.evidence->>'PriceBasis' AND (period->>'Start')::date<=t.target
      AND (period->>'End')::date>t.target HAVING count(*)=1
) w ON true;

-- @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Realized outcome check
-- One synthetic record is a whole, source-aggregated measurement period.
CREATE TABLE accuracy_actual (
    vintage_id uuid PRIMARY KEY, ingested_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    unit_id text NOT NULL, competitor text NOT NULL, brand text NOT NULL, market text NOT NULL,
    currency text NOT NULL, physical_unit text NOT NULL, price_basis text NOT NULL, calendar text NOT NULL,
    starts date NOT NULL, ends date NOT NULL CHECK (ends>starts), complete boolean NOT NULL,
    list_price numeric NOT NULL, promotion numeric NOT NULL, rebate numeric NOT NULL, surcharge numeric NOT NULL,
    sources text[] NOT NULL CHECK (cardinality(sources)>0),
    created_by_issuer text NOT NULL DEFAULT 'local-installation', created_by_subject text NOT NULL DEFAULT 'materialization'
);
CREATE INDEX comparable_actuals ON accuracy_actual(unit_id,competitor,brand,market,starts,ends,ingested_at,vintage_id)
    WHERE complete;
CREATE TABLE accuracy_cutoff (
    singleton boolean PRIMARY KEY DEFAULT true CHECK(singleton),
    next_due timestamptz NOT NULL DEFAULT date_trunc('day',now(),'UTC')
);
INSERT INTO accuracy_cutoff DEFAULT VALUES;

-- @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
-- @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Realized outcome check
-- A refresh queues the existing population even if staging never reaches publication.
-- Publication queues the newly eligible cells in the same transaction as the switch.
CREATE TABLE accuracy_refresh_cutoff (due timestamptz PRIMARY KEY);
CREATE FUNCTION enqueue_accuracy_cutoff() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
    INSERT INTO accuracy_refresh_cutoff VALUES
        (CASE WHEN TG_OP='INSERT' THEN NEW.created_at ELSE NEW.updated_at END)
        ON CONFLICT DO NOTHING;
    RETURN NEW;
END $$;
CREATE TRIGGER accuracy_refresh AFTER INSERT ON forecast_publication
    FOR EACH ROW EXECUTE FUNCTION enqueue_accuracy_cutoff();
CREATE TRIGGER accuracy_publication AFTER UPDATE OF published ON forecast_publication
    FOR EACH ROW WHEN (NEW.published AND NOT OLD.published) EXECUTE FUNCTION enqueue_accuracy_cutoff();

-- @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Realized Outcome
-- @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Realized outcome check
CREATE TABLE accuracy_outcome (
    forecast_id uuid PRIMARY KEY, cutoff timestamptz NOT NULL, starts date NOT NULL, ends date NOT NULL,
    observed_price numeric NOT NULL, actual_vintage uuid NOT NULL REFERENCES accuracy_actual,
    sources text[] NOT NULL, move numeric NOT NULL, signed_error numeric NOT NULL,
    verdict text NOT NULL CHECK(verdict IN ('Right','Right direction','Wrong')),
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL DEFAULT 'local-installation', created_by_subject text NOT NULL DEFAULT 'materialization'
);
CREATE TABLE accuracy_disposition (
    forecast_id uuid PRIMARY KEY, cutoff timestamptz NOT NULL,
    state text NOT NULL, reason text NOT NULL, signed_error numeric
);
DO $$
BEGIN
    IF EXISTS (SELECT FROM pg_roles WHERE rolname='intake_query') THEN
        GRANT SELECT ON accuracy_forecast,accuracy_outcome,accuracy_disposition TO intake_query;
    END IF;
END $$;
