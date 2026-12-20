CREATE SCHEMA query_intake;
-- @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source
CREATE TABLE query_intake.committed_live_forecast (
    forecast_id uuid PRIMARY KEY,
    pinned_key jsonb NOT NULL UNIQUE,
    result jsonb NOT NULL
);
-- @app-spec specs/application/technical/glossary-and-grounding.md § Guaranteed grounding
CREATE TABLE query_intake.glossary (
    business_unit_id integer PRIMARY KEY REFERENCES control_plane.business_unit(id),
    entities text[] NOT NULL
);
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit scope
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Question outcomes and deliveries
CREATE TABLE query_intake.question_audit (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    resource_id uuid NOT NULL UNIQUE DEFAULT gen_random_uuid(),
    occurred_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    action_type text NOT NULL DEFAULT 'question_asked' CHECK (action_type='question_asked'),
    issuer text NOT NULL, subject text NOT NULL,
    actor_role text GENERATED ALWAYS AS (CASE WHEN outcome='query_denied' THEN NULL ELSE 'query_user' END) STORED,
    delivered_answer_id bigint CHECK (delivered_answer_id IS NULL),
    business_unit_id integer REFERENCES control_plane.business_unit(id),
    outcome text NOT NULL CHECK (outcome IN ('query_denied','clarification_needed','predict_failed'))
);
