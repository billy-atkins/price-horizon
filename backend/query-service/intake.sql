CREATE SCHEMA query_intake;
-- @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source
CREATE TABLE query_intake.committed_live_forecast (
    committed_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    forecast_id uuid PRIMARY KEY,
    pinned_key jsonb NOT NULL UNIQUE,
    result jsonb NOT NULL
);
-- @app-spec specs/application/technical/glossary-and-grounding.md § Guaranteed grounding
CREATE TABLE query_intake.glossary (
    business_unit_id integer PRIMARY KEY REFERENCES control_plane.business_unit(id),
    entities text[] NOT NULL,
    measures jsonb NOT NULL DEFAULT '{}'
);

-- @app-spec specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings
-- @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
CREATE TABLE query_intake.unit_settings (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    business_unit_id integer NOT NULL REFERENCES control_plane.business_unit(id),
    settings jsonb NOT NULL,
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL,
    created_by_subject text NOT NULL,
    CHECK (coalesce(settings->>'Version','') <> '')
);
CREATE UNIQUE INDEX unit_settings_version ON query_intake.unit_settings(business_unit_id,(settings->>'Version'));

-- @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Delivered Answer
-- @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
CREATE TABLE query_intake.brand_position (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    business_unit_id integer NOT NULL REFERENCES control_plane.business_unit(id),
    brand text NOT NULL,
    market text NOT NULL,
    product text NOT NULL,
    observed_on date NOT NULL,
    currency text NOT NULL,
    metric text NOT NULL,
    price numeric,
    source text NOT NULL,
    margin_targets numeric[] NOT NULL,
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL,
    created_by_subject text NOT NULL,
    UNIQUE (business_unit_id, brand, market, source)
);

-- @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
CREATE EXTENSION IF NOT EXISTS vector;

-- @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
-- @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Live forecast inputs
CREATE TABLE query_intake.forecast_input (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    business_unit_id integer NOT NULL REFERENCES control_plane.business_unit(id),
    competitor text NOT NULL,
    brand text NOT NULL,
    market text NOT NULL,
    metric text NOT NULL,
    vintage text NOT NULL,
    kind text NOT NULL CHECK (kind IN ('observations','term','signal')),
    reference text NOT NULL,
    payload jsonb NOT NULL,
    embedding vector,
    embedding_model text,
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL,
    created_by_subject text NOT NULL,
    CHECK (kind <> 'signal' OR (embedding IS NOT NULL AND embedding_model IS NOT NULL AND
        embedding_model <> '' AND reference = payload->>'Reference')),
    UNIQUE (business_unit_id, competitor, brand, market, metric, vintage, kind, reference)
);
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Delivered Answer
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
CREATE TABLE query_intake.forecast_reference (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    forecast_id uuid NOT NULL UNIQUE,
    publication_id uuid NOT NULL,
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL,
    created_by_subject text NOT NULL
);

-- @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Delivered Answer
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
CREATE TABLE query_intake.delivered_answer (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    resource_id uuid NOT NULL UNIQUE,
    effective_price_forecast_id bigint NOT NULL REFERENCES query_intake.forecast_reference(id),
    representation json NOT NULL,
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL,
    created_by_subject text NOT NULL
);

-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Delivery confirmation
CREATE TABLE query_intake.delivery_receipt (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    delivered_answer_id bigint NOT NULL UNIQUE REFERENCES query_intake.delivered_answer(id),
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL,
    created_by_subject text NOT NULL
);

-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit scope
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Question outcomes and deliveries
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/identity-and-access.md § Writer identity
CREATE TABLE query_intake.question_audit (
    created_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    created_by_issuer text NOT NULL, created_by_subject text NOT NULL,
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    resource_id uuid NOT NULL UNIQUE DEFAULT gen_random_uuid(),
    occurred_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    action_type text NOT NULL DEFAULT 'question_asked' CHECK (action_type='question_asked'),
    issuer text NOT NULL, subject text NOT NULL,
    actor_role text GENERATED ALWAYS AS (CASE WHEN outcome='query_denied' THEN NULL ELSE 'query_user' END) STORED,
    delivered_answer_id bigint UNIQUE REFERENCES query_intake.delivered_answer(id),
    business_unit_id integer REFERENCES control_plane.business_unit(id),
    outcome text NOT NULL,
    CHECK ((outcome IN ('query_denied','clarification_needed','predict_failed') AND delivered_answer_id IS NULL)
        OR (outcome IN ('answer_produced','position_failed','simulate_failed') AND delivered_answer_id IS NOT NULL
            AND business_unit_id IS NOT NULL))
);

-- @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
-- @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation
CREATE OR REPLACE VIEW query_intake.source_units AS SELECT code FROM control_plane.business_unit;
