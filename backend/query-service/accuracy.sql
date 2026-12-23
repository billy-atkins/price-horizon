-- @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Realized outcome check
-- Pre-upgrade rows are first known to exist at upgrade. Never backdate them.
ALTER TABLE query_intake.committed_live_forecast
    ADD COLUMN IF NOT EXISTS committed_at timestamptz NOT NULL DEFAULT transaction_timestamp();
GRANT SELECT ON query_intake.committed_live_forecast TO materialization;

-- @app-spec specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report § History available for counting
CREATE TABLE IF NOT EXISTS query_intake.accuracy_history (
    measure text PRIMARY KEY CHECK (measure IN ('questions','receipts')),
    continuous_from timestamptz NOT NULL DEFAULT transaction_timestamp(),
    purged_through timestamptz
);
INSERT INTO query_intake.accuracy_history(measure) VALUES ('questions'),('receipts') ON CONFLICT DO NOTHING;
GRANT SELECT ON query_intake.accuracy_history TO intake_query;
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Audit log purge
-- @app-spec specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report § History available for counting
-- Called in the purge transaction for each applied boundary and at scan completion,
-- including a scan with zero candidates. A longer retention period never moves it back.
CREATE OR REPLACE FUNCTION query_intake.record_purge_cutoff(boundary timestamptz) RETURNS void
LANGUAGE plpgsql AS $$
BEGIN
    IF boundary IS NULL OR boundary > clock_timestamp() THEN
        RAISE EXCEPTION 'Invalid retention boundary';
    END IF;
    UPDATE query_intake.accuracy_history SET purged_through=boundary
    WHERE purged_through IS NULL OR purged_through<boundary;
END $$;
REVOKE EXECUTE ON FUNCTION query_intake.record_purge_cutoff(timestamptz) FROM PUBLIC;
-- Any purge invalidates pages frozen with previously retained details.
CREATE OR REPLACE FUNCTION query_intake.advance_accuracy_history() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
    IF nullif(current_setting('pricehorizon.purge_cutoff',true),'') IS NOT NULL THEN
        PERFORM query_intake.record_purge_cutoff(current_setting('pricehorizon.purge_cutoff')::timestamptz);
    END IF;
    UPDATE query_intake.accuracy_history
    SET purged_through=greatest(purged_through,coalesce(
        (SELECT max(occurred_at) FROM removed_questions) + interval '1 microsecond',purged_through))
    WHERE measure='questions';
    RETURN NULL;
END $$;
CREATE OR REPLACE TRIGGER accuracy_questions AFTER DELETE ON query_intake.question_audit
    REFERENCING OLD TABLE AS removed_questions FOR EACH STATEMENT EXECUTE FUNCTION query_intake.advance_accuracy_history();
CREATE OR REPLACE FUNCTION query_intake.advance_receipt_history() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
    IF nullif(current_setting('pricehorizon.purge_cutoff',true),'') IS NOT NULL THEN
        PERFORM query_intake.record_purge_cutoff(current_setting('pricehorizon.purge_cutoff')::timestamptz);
    END IF;
    UPDATE query_intake.accuracy_history
    SET purged_through=greatest(purged_through,
        (SELECT max(created_at) FROM removed_receipts) + interval '1 microsecond')
    WHERE measure='receipts';
    RETURN NULL;
END $$;
CREATE OR REPLACE TRIGGER accuracy_receipts AFTER DELETE ON query_intake.delivery_receipt
    REFERENCING OLD TABLE AS removed_receipts FOR EACH STATEMENT EXECUTE FUNCTION query_intake.advance_receipt_history();
GRANT SELECT (occurred_at) ON query_intake.question_audit TO intake_query;

-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/identity-and-access.md § Platform admin access
-- @app-spec specs/application/technical/identity-and-access.md § Writer identity
CREATE TABLE IF NOT EXISTS query_intake.accuracy_access (
    created_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    created_by_issuer text NOT NULL, created_by_subject text NOT NULL,
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    issuer text NOT NULL, subject text NOT NULL, generation bigint NOT NULL,
    occurred_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    actor_role text NOT NULL DEFAULT 'platform_admin' CHECK(actor_role='platform_admin'),
    action_type text NOT NULL DEFAULT 'accuracy_report_viewed' CHECK(action_type='accuracy_report_viewed')
);
GRANT INSERT (issuer,subject,generation) ON query_intake.accuracy_access TO intake_query;
GRANT SELECT (enabled,generation) ON control_plane.support_permission TO intake_query;
GRANT SELECT (digest,issuer,subject,generation,expires_at,platform_grants) ON control_plane.support_session TO intake_query;
