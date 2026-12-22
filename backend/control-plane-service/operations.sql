-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/identity-and-access.md § Writer identity
ALTER TABLE query_intake.question_audit ADD COLUMN IF NOT EXISTS no_query_grant boolean NOT NULL DEFAULT false;
GRANT INSERT(no_query_grant) ON query_intake.question_audit TO intake_query;
-- Existing events may have no evidence of the writer. Do not backfill the actor as the writer.
DO $upgrade$
DECLARE target regclass;
BEGIN
    FOREACH target IN ARRAY ARRAY['query_intake.question_audit'::regclass,'query_intake.accuracy_access'::regclass,
        'control_plane.support_audit'::regclass,'control_plane.routing_audit'::regclass] LOOP
        IF NOT EXISTS(SELECT FROM pg_attribute WHERE attrelid=target AND attname='created_at' AND NOT attisdropped) THEN
            EXECUTE format('ALTER TABLE %s ADD created_at timestamptz, ADD created_by_issuer text, ADD created_by_subject text', target);
            EXECUTE format('ALTER TABLE %s ALTER created_at SET DEFAULT clock_timestamp(),
                ADD CONSTRAINT writer_required CHECK (created_at IS NOT NULL AND created_by_issuer IS NOT NULL AND created_by_subject IS NOT NULL) NOT VALID',target);
            IF target='control_plane.routing_audit'::regclass THEN
                ALTER TABLE control_plane.routing_audit ALTER created_by_issuer SET DEFAULT 'local-installation',
                    ALTER created_by_subject SET DEFAULT 'system';
            END IF;
        END IF;
    END LOOP;
END $upgrade$;
GRANT INSERT(created_by_issuer,created_by_subject) ON query_intake.question_audit,query_intake.accuracy_access TO intake_query;

-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit scope
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Recorded changes
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/identity-and-access.md § Writer identity
CREATE TABLE IF NOT EXISTS control_plane.operation_event (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    resource_id uuid NOT NULL UNIQUE DEFAULT gen_random_uuid(),
    origin text NOT NULL, origin_key text NOT NULL,
    occurred_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    business_unit_id integer REFERENCES control_plane.business_unit(id),
    actor_issuer text NOT NULL, actor_subject text NOT NULL, actor_role text,
    action_type text NOT NULL, outcome text NOT NULL,
    changed_field text, previous_value jsonb, new_value jsonb,
    delivery bigint, evidence jsonb,
    created_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    created_by_issuer text NOT NULL, created_by_subject text NOT NULL,
    UNIQUE(origin,origin_key)
);

-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit scope
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Recorded changes
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
-- @app-spec specs/application/technical/identity-and-access.md § Writer identity
-- Project only event fields. Configuration snapshots and replay requests are never audit payloads.
CREATE OR REPLACE FUNCTION control_plane.capture_event(kind text, item jsonb, legacy boolean)
RETURNS void LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,control_plane AS $$
DECLARE
    field_name text := item->>'changed_field';
    hidden boolean := coalesce(field_name ~* 'credential|password|secret|token',false);
    unit_id integer := (item->>'business_unit_id')::integer;
    writer text := item->>'created_by_issuer';
    occurred timestamptz := coalesce(item->>'occurred_at',item->>'created_at')::timestamptz;
BEGIN
    INSERT INTO operation_event(origin,origin_key,resource_id,occurred_at,business_unit_id,actor_issuer,actor_subject,
        actor_role,action_type,outcome,changed_field,previous_value,new_value,delivery,created_at,created_by_issuer,created_by_subject,evidence)
    VALUES(kind,item->>'id',coalesce((item->>'resource_id')::uuid,gen_random_uuid()),occurred,unit_id,
        coalesce(item->>'actor_issuer',item->>'issuer','local-installation'),
        coalesce(item->>'actor_subject',item->>'subject',item->>'actor'),
        coalesce(item->>'actor_role',CASE WHEN kind='support_audit' THEN 'platform_admin' END),
        coalesce(item->>'action_type','configuration_changed'),coalesce(item->>'outcome','success'),
        field_name,CASE WHEN NOT hidden THEN item->'previous_value' END,CASE WHEN NOT hidden THEN item->'new_value' END,
        (item->>'delivered_answer_id')::bigint,coalesce((item->>'created_at')::timestamptz,clock_timestamp()),
        coalesce(writer,'local-installation'),coalesce(item->>'created_by_subject','migration'),
        CASE WHEN legacy AND writer IS NULL THEN '{"originalWriterUnknown":true}'::jsonb
             WHEN kind='question_audit' AND item->>'no_query_grant'='true' AND item->>'outcome'='query_denied'
             THEN '{"noQueryGrant":true}'::jsonb END)
    ON CONFLICT(origin,origin_key) DO NOTHING;
END $$;
REVOKE ALL ON FUNCTION control_plane.capture_event(text,jsonb,boolean) FROM PUBLIC;

-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
CREATE OR REPLACE FUNCTION control_plane.capture_insert() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,control_plane AS $$
BEGIN
    PERFORM capture_event(TG_TABLE_NAME,to_jsonb(NEW),false);
    RETURN NEW;
END $$;
REVOKE ALL ON FUNCTION control_plane.capture_insert() FROM PUBLIC;

-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
DO $install$
DECLARE src regclass;
BEGIN
    FOREACH src IN ARRAY ARRAY['query_intake.question_audit'::regclass,'query_intake.accuracy_access'::regclass,
        'control_plane.support_audit'::regclass,'control_plane.routing_audit'::regclass,
        'control_plane.mapping_audit'::regclass,'control_plane.unit_change'::regclass] LOOP
        IF NOT EXISTS(SELECT FROM pg_trigger WHERE tgrelid=src AND tgname='operation_insert') THEN
            EXECUTE format('LOCK TABLE %s IN SHARE ROW EXCLUSIVE MODE',src);
            EXECUTE format('SELECT control_plane.capture_event(%L,to_jsonb(t),true) FROM %s t ORDER BY id',
                (SELECT relname FROM pg_class WHERE oid=src),src);
            EXECUTE format('CREATE TRIGGER operation_insert AFTER INSERT ON %s FOR EACH ROW EXECUTE FUNCTION control_plane.capture_insert()',src);
        END IF;
    END LOOP;
END $install$;

-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Audit log purge
CREATE TABLE IF NOT EXISTS control_plane.history_policy (
    singleton boolean PRIMARY KEY DEFAULT true CHECK(singleton),
    months integer NOT NULL DEFAULT 12 CHECK(months>=12),
    cutoff timestamptz,
    created_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    created_by_issuer text NOT NULL DEFAULT 'local-installation',
    created_by_subject text NOT NULL DEFAULT 'system',
    updated_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    updated_by_issuer text NOT NULL DEFAULT 'local-installation',
    updated_by_subject text NOT NULL DEFAULT 'system'
);
INSERT INTO control_plane.history_policy(cutoff) SELECT max(purged_through) FROM query_intake.accuracy_history ON CONFLICT DO NOTHING;
GRANT SELECT ON control_plane.history_policy TO control_plane_reader;

-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Audit log purge
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Open Questions
CREATE OR REPLACE FUNCTION control_plane.raise_retention(period integer, authority text, operator_id text)
RETURNS boolean LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,control_plane AS $$
DECLARE old_period integer;
BEGIN
    SELECT months INTO old_period FROM history_policy FOR UPDATE;
    IF period<=old_period THEN RETURN period=old_period; END IF;
    UPDATE history_policy SET months=period,updated_at=clock_timestamp(),updated_by_issuer=authority,updated_by_subject=operator_id;
    INSERT INTO operation_event(origin,origin_key,actor_issuer,actor_subject,actor_role,action_type,outcome,
        changed_field,previous_value,new_value,created_by_issuer,created_by_subject)
    VALUES ('retention',period::text,authority,operator_id,'platform_admin','configuration_changed','success',
        'retention_period',to_jsonb(old_period),to_jsonb(period),authority,operator_id);
    RETURN true;
END $$;
REVOKE ALL ON FUNCTION control_plane.raise_retention(integer,text,text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION control_plane.raise_retention(integer,text,text) TO control_plane_reader;

-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Audit log purge
CREATE TABLE IF NOT EXISTS control_plane.purge_run (
    run_day date PRIMARY KEY, started_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    greatest_deleted timestamptz, completed_at timestamptz
);
CREATE TABLE IF NOT EXISTS control_plane.purge_candidate (
    run_day date REFERENCES control_plane.purge_run, event_id bigint, PRIMARY KEY(run_day,event_id)
);

-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Audit log purge
-- One candidate per transaction. A retry resumes the same ordered scan.
CREATE OR REPLACE FUNCTION control_plane.purge_next()
RETURNS boolean LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,control_plane SET timezone='UTC' AS $$
DECLARE run purge_run; boundary timestamptz; next_id bigint; entry operation_event; period integer;
BEGIN
    SELECT months INTO period FROM history_policy FOR UPDATE;
    SELECT * INTO run FROM purge_run WHERE completed_at IS NULL ORDER BY run_day LIMIT 1 FOR UPDATE;
    IF NOT FOUND THEN
        INSERT INTO purge_run(run_day) VALUES(current_date) ON CONFLICT DO NOTHING RETURNING * INTO run;
        IF NOT FOUND THEN RETURN false; END IF;
        INSERT INTO purge_candidate SELECT run.run_day,id FROM operation_event
            WHERE occurred_at < run.started_at - make_interval(months=>period) AND action_type<>'retention_purge';
        RETURN true;
    END IF;
    boundary := run.started_at - make_interval(months=>period);
    SELECT event_id INTO next_id FROM purge_candidate WHERE run_day=run.run_day ORDER BY event_id LIMIT 1;
    IF FOUND THEN
        DELETE FROM purge_candidate WHERE run_day=run.run_day AND event_id=next_id;
        SELECT * INTO entry FROM operation_event WHERE id=next_id FOR UPDATE;
        IF NOT FOUND OR entry.occurred_at>=boundary OR entry.action_type='retention_purge'
            OR (entry.origin='routing_audit' AND entry.origin_key=(SELECT max(id)::text FROM routing_audit))
        THEN RETURN true; END IF;
        PERFORM set_config('pricehorizon.purge_cutoff',boundary::text,true);
        CASE entry.origin
        WHEN 'question_audit' THEN
            DELETE FROM query_intake.delivery_receipt WHERE delivered_answer_id=entry.delivery;
            DELETE FROM query_intake.question_audit WHERE id=entry.origin_key::bigint;
            DELETE FROM query_intake.delivered_answer WHERE id=entry.delivery;
        WHEN 'accuracy_access' THEN DELETE FROM query_intake.accuracy_access WHERE id=entry.origin_key::uuid;
        WHEN 'mapping_audit' THEN DELETE FROM mapping_audit WHERE id=entry.origin_key::bigint;
        WHEN 'support_audit' THEN DELETE FROM support_audit WHERE id=entry.origin_key::uuid;
        WHEN 'routing_audit' THEN DELETE FROM routing_audit WHERE id=entry.origin_key::bigint;
        ELSE NULL;
        END CASE;
        DELETE FROM operation_event WHERE id=entry.id;
        UPDATE purge_run SET greatest_deleted=greatest(greatest_deleted,boundary) WHERE run_day=run.run_day;
    ELSE
        boundary := coalesce(run.greatest_deleted,boundary);
        UPDATE purge_run SET completed_at=clock_timestamp() WHERE run_day=run.run_day;
        INSERT INTO operation_event(origin,origin_key,actor_issuer,actor_subject,actor_role,action_type,outcome,
            evidence,created_by_issuer,created_by_subject)
        VALUES ('purge',run.run_day::text,'local-installation','system','platform_admin','retention_purge','success',
            jsonb_build_object('runId',run.run_day,'cutoff',boundary),'local-installation','system');
    END IF;
    UPDATE history_policy SET cutoff=greatest(cutoff,boundary),updated_at=clock_timestamp(),
        updated_by_issuer='local-installation',updated_by_subject='system' WHERE cutoff IS NULL OR cutoff<boundary;
    PERFORM query_intake.record_purge_cutoff(boundary);
    RETURN true;
END $$;
REVOKE ALL ON FUNCTION control_plane.purge_next() FROM PUBLIC;
GRANT USAGE ON SCHEMA control_plane TO materialization;
GRANT EXECUTE ON FUNCTION control_plane.purge_next() TO materialization;

-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Refresh request intake
-- @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Unit refresh
CREATE TABLE IF NOT EXISTS control_plane.refresh_request (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    request_id uuid UNIQUE NOT NULL,
    unit text NOT NULL REFERENCES control_plane.business_unit(code),
    created_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    created_by_issuer text NOT NULL, created_by_subject text NOT NULL,
    dispatched_at timestamptz
);
CREATE TABLE IF NOT EXISTS control_plane.refresh_run (
    run_id text PRIMARY KEY, unit text NOT NULL, result text NOT NULL,
    first_trigger timestamptz, last_trigger timestamptz,
    triggers jsonb, completed_at timestamptz
);
GRANT SELECT, INSERT, UPDATE(dispatched_at) ON control_plane.refresh_request TO control_plane_reader;
GRANT SELECT, INSERT, UPDATE ON control_plane.refresh_run TO materialization;
GRANT SELECT ON control_plane.refresh_run TO control_plane_reader;

-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
-- @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Refresh request intake
CREATE OR REPLACE FUNCTION control_plane.record_refresh() RETURNS trigger LANGUAGE plpgsql SECURITY DEFINER
SET search_path=pg_catalog,control_plane AS $$
BEGIN
    INSERT INTO operation_event(origin,origin_key,business_unit_id,occurred_at,actor_issuer,actor_subject,actor_role,
        action_type,outcome,changed_field,previous_value,new_value,created_by_issuer,created_by_subject)
    SELECT 'refresh',NEW.request_id::text,id,NEW.created_at,NEW.created_by_issuer,NEW.created_by_subject,
        'control_plane_admin','configuration_changed','accepted','Out-of-cycle materialization',NULL,
        to_jsonb(NEW.request_id),NEW.created_by_issuer,NEW.created_by_subject
    FROM business_unit WHERE code=NEW.unit;
    RETURN NEW;
END $$;
CREATE OR REPLACE TRIGGER record_refresh AFTER INSERT ON control_plane.refresh_request
    FOR EACH ROW EXECUTE FUNCTION control_plane.record_refresh();

-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
DO $bootstrap$
BEGIN
    IF to_regclass('control_plane.initial_setup') IS NOT NULL THEN
        INSERT INTO control_plane.operation_event(origin,origin_key,occurred_at,actor_issuer,actor_subject,actor_role,
            action_type,outcome,created_by_issuer,created_by_subject)
        SELECT 'setup','initial',installed_at,'local-installation',principal,'client_infrastructure',
            'onboarding','success','local-installation',principal FROM control_plane.initial_setup;
        DROP TABLE control_plane.initial_setup;
    END IF;
END $bootstrap$;

-- @app-spec specs/application/product/platform-and-compliance-operations/versioned-upgrades.md § Versioned Upgrades
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Release activation
ALTER TABLE control_plane.installed_versions ADD COLUMN IF NOT EXISTS revision bigint NOT NULL DEFAULT 0;
CREATE OR REPLACE VIEW query_intake.active_release AS SELECT application_version,models,revision FROM control_plane.installed_versions;
GRANT SELECT ON query_intake.active_release TO scheduled_query,intake_query,materialization;
GRANT SELECT ON control_plane.installed_versions TO materialization;
CREATE OR REPLACE VIEW control_plane.installation_logging AS
SELECT coalesce((SELECT threshold FROM control_plane.log_policy WHERE business_unit_id IS NULL
    AND (until_utc IS NULL OR until_utc>clock_timestamp()) ORDER BY id DESC LIMIT 1),'info') AS threshold;
GRANT SELECT ON control_plane.installation_logging TO control_plane_reader;
-- Only local infrastructure (the schema owner) can elect and attest staged artifacts.
CREATE TABLE IF NOT EXISTS control_plane.election (
    attempt uuid PRIMARY KEY, expected_revision bigint NOT NULL, package uuid NOT NULL,
    application_version text CHECK (length(trim(application_version))>0),
    models jsonb NOT NULL CHECK(jsonb_typeof(models)='object'),
    routing_revision bigint NOT NULL, operator_issuer text NOT NULL, operator_subject text NOT NULL,
    managed boolean NOT NULL, created_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    created_by_issuer text NOT NULL DEFAULT 'local-installation', created_by_subject text NOT NULL DEFAULT session_user
);
CREATE TABLE IF NOT EXISTS control_plane.staged_artifact (
    package uuid, component text, version text NOT NULL,
    PRIMARY KEY(package,component)
);
CREATE TABLE IF NOT EXISTS control_plane.activation (
    attempt uuid PRIMARY KEY REFERENCES control_plane.election, result jsonb NOT NULL,
    created_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    created_by_issuer text NOT NULL, created_by_subject text NOT NULL
);

-- @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
-- @app-spec specs/application/technical/identity-and-access.md § Platform admin access
CREATE OR REPLACE FUNCTION control_plane.current_support(secret bytea)
RETURNS TABLE(authority text, principal text) LANGUAGE sql SECURITY DEFINER SET search_path=pg_catalog,control_plane AS $$
    SELECT s.issuer,s.subject FROM support_session s JOIN support_permission p USING(generation)
    WHERE p.enabled AND s.digest=secret AND s.expires_at>clock_timestamp()
    AND (cardinality(s.platform_grants)=0 OR EXISTS (SELECT FROM unit_claim_mapping m
        WHERE m.role='platform_admin' AND m.business_unit_id IS NULL AND m.resource_id=ANY(s.platform_grants) FOR SHARE))
    FOR SHARE OF s,p
$$;
REVOKE ALL ON FUNCTION control_plane.current_support(bytea) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION control_plane.current_support(bytea) TO control_plane_reader;

-- @app-spec specs/application/product/platform-and-compliance-operations/versioned-upgrades.md § Versioned Upgrades
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Release activation
-- @app-spec specs/application/technical/identity-and-access.md § Platform admin access
-- @app-spec specs/application/technical/identity-and-access.md § Writer identity
CREATE OR REPLACE FUNCTION control_plane.activate(ticket uuid, elected uuid, secret bytea DEFAULT NULL)
RETURNS jsonb LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,control_plane AS $$
DECLARE binding election; active installed_versions; routing routing_source; response jsonb; versions jsonb;
    authority text:='local-installation'; principal text:=session_user; status text:='failure';
BEGIN
    SELECT * INTO binding FROM election  WHERE attempt=ticket AND package=elected FOR UPDATE;
    IF NOT FOUND OR binding.managed<>(secret IS NOT NULL) THEN RETURN NULL; END IF;
    IF binding.managed THEN SELECT * INTO authority,principal FROM current_support(secret); END IF;
    IF authority IS DISTINCT FROM binding.operator_issuer OR principal IS DISTINCT FROM binding.operator_subject
        THEN RETURN NULL; END IF;
    SELECT result INTO response FROM activation WHERE attempt=ticket;
    IF FOUND THEN RETURN response; END IF;
    SELECT * INTO STRICT active FROM installed_versions FOR UPDATE;
    SELECT * INTO STRICT routing FROM routing_source FOR SHARE;
    IF active.revision=binding.expected_revision AND routing.revision=binding.routing_revision THEN
        LOCK TABLE staged_artifact IN SHARE MODE;
        IF binding.models ? 'application' OR EXISTS (SELECT FROM jsonb_object_keys(active.models) AS key WHERE NOT binding.models ? key)
            OR NOT binding.models ? 'interpreter'
            OR EXISTS (SELECT FROM jsonb_each(binding.models) WHERE jsonb_typeof(value)<>'string' OR trim(value#>>'{}')='')
            OR EXISTS (SELECT FROM jsonb_each_text(binding.models || jsonb_build_object('application',
                coalesce(binding.application_version,active.application_version))) pin
                WHERE NOT EXISTS(SELECT FROM staged_artifact s WHERE s.package=elected AND s.component=pin.key AND s.version=pin.value))
            THEN RETURN '{"outcome":"pending"}'; END IF;
        UPDATE installed_versions SET application_version=coalesce(binding.application_version,application_version),
            models=binding.models, revision=revision+1 RETURNING * INTO active;
        versions:=jsonb_build_object('applicationVersion',active.application_version,'models',active.models,
            'externalRoutes',routing.routes,'revision',active.revision);
        status:='success';
    END IF;
    response:=jsonb_strip_nulls(jsonb_build_object('attemptId',ticket,'outcome',status,'versions',versions));
    INSERT INTO activation(attempt,result,created_by_issuer,created_by_subject) VALUES(ticket,response,authority,principal);
    INSERT INTO operation_event(origin,origin_key,actor_issuer,actor_subject,actor_role,action_type,outcome,evidence,
        created_by_issuer,created_by_subject)
    VALUES('activation',ticket::text,authority,principal,CASE WHEN binding.managed THEN 'platform_admin' ELSE 'client_infrastructure' END,
        'upgrade',status,response,authority,principal);
    RETURN response;
END $$;
REVOKE ALL ON FUNCTION control_plane.activate(uuid,uuid,bytea) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION control_plane.activate(uuid,uuid,bytea) TO control_plane_reader;

-- @app-spec specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility § Reviewing audit activity
-- @app-spec specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility § Values in the change history
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit scope
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Audit readers
CREATE OR REPLACE VIEW control_plane.history AS
SELECT e.*, b.code AS unit, d.resource_id AS delivery_id, d.representation::jsonb AS answer, r.created_at AS received
FROM control_plane.operation_event e LEFT JOIN control_plane.business_unit b ON b.id=e.business_unit_id
LEFT JOIN query_intake.delivered_answer d ON d.id=e.delivery
LEFT JOIN query_intake.delivery_receipt r ON r.delivered_answer_id=e.delivery;
GRANT SELECT ON control_plane.history TO control_plane_reader;

-- @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Application Log
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
-- @app-spec specs/application/technical/identity-and-access.md § Platform admin access
CREATE TABLE IF NOT EXISTS control_plane.signal (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, recorded_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    attributes jsonb NOT NULL
);
GRANT SELECT,INSERT,DELETE ON control_plane.signal TO control_plane_reader;
CREATE OR REPLACE FUNCTION control_plane.record_view(secret bytea, target text) RETURNS boolean
LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,control_plane AS $$
BEGIN
    INSERT INTO operation_event(origin,origin_key,actor_issuer,actor_subject,actor_role,action_type,outcome,evidence,
        created_by_issuer,created_by_subject)
    SELECT 'viewer',gen_random_uuid()::text,authority,principal,'platform_admin','diagnostic log access','success',
        jsonb_build_object('viewer',target),authority,principal FROM current_support(secret);
    RETURN FOUND;
END $$;
REVOKE ALL ON FUNCTION control_plane.record_view(bytea,text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION control_plane.record_view(bytea,text) TO control_plane_reader;

-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
-- @app-spec specs/application/technical/identity-and-access.md § Writer identity
-- @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Refresh request intake
-- @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Unit refresh
-- Project finalized operational results separately from manual configuration changes.
CREATE OR REPLACE FUNCTION control_plane.finish_refresh() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,control_plane AS $$
BEGIN
    IF NEW.completed_at IS NULL OR (TG_OP='UPDATE' AND OLD.completed_at IS NOT NULL) THEN RETURN NEW; END IF;
    INSERT INTO operation_event(origin,origin_key,business_unit_id,occurred_at,actor_issuer,actor_subject,
        action_type,outcome,evidence,created_by_issuer,created_by_subject)
    SELECT 'refresh_run',NEW.run_id,b.id,NEW.completed_at,'local-installation','system','refresh_completed',NEW.result,
        jsonb_build_object('runId',NEW.run_id,'firstTrigger',NEW.first_trigger,'lastTrigger',NEW.last_trigger,
            'triggers',(SELECT jsonb_agg(jsonb_strip_nulls(jsonb_build_object('kind',t->'kind',
                'requestId',t->'request','source',t->'source','first',t->'first','last',t->'last')))
                FROM jsonb_array_elements(NEW.triggers) t)),
        'local-installation',session_user
    FROM business_unit b WHERE b.code=NEW.unit;
    RETURN NEW;
END $$;
CREATE OR REPLACE TRIGGER refresh_completed AFTER INSERT OR UPDATE ON control_plane.refresh_run
    FOR EACH ROW EXECUTE FUNCTION control_plane.finish_refresh();

-- @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Application Log
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Release activation
GRANT USAGE ON SCHEMA query_intake TO control_plane_reader;
GRANT SELECT ON query_intake.active_release TO control_plane_reader;

-- @app-spec specs/application/product/platform-and-compliance-operations/versioned-upgrades.md § Versioned Upgrades
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Release activation
-- @app-spec specs/application/technical/identity-and-access.md § Platform admin access
-- A terminal replay never consults the current runtime. Only a bound open attempt can request a probe.
CREATE OR REPLACE FUNCTION control_plane.probe_pin(ticket uuid, elected uuid, secret bytea)
RETURNS text LANGUAGE sql SECURITY DEFINER SET search_path=pg_catalog,control_plane AS $$
    SELECT e.models->>'interpreter' FROM election e
    JOIN current_support(secret) s ON s.authority=e.operator_issuer AND s.principal=e.operator_subject
    JOIN installed_versions v ON v.revision=e.expected_revision
    JOIN routing_source r ON r.revision=e.routing_revision
    WHERE e.managed AND e.attempt=ticket AND e.package=elected
        AND NOT EXISTS(SELECT FROM activation a WHERE a.attempt=e.attempt) FOR UPDATE OF e
$$;
REVOKE ALL ON FUNCTION control_plane.probe_pin(uuid,uuid,bytea) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION control_plane.probe_pin(uuid,uuid,bytea) TO control_plane_reader;

-- @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Application Log
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
GRANT SELECT ON control_plane.installation_logging TO intake_query, materialization;
-- Separate stable references from diagnostic output. Expire the lookup with the viewer records.
CREATE TABLE IF NOT EXISTS control_plane.diagnostic_actor (
    reference uuid NOT NULL DEFAULT gen_random_uuid() UNIQUE,
    issuer text NOT NULL, subject text NOT NULL, last_used timestamptz NOT NULL DEFAULT clock_timestamp(),
    PRIMARY KEY(issuer,subject)
);
CREATE OR REPLACE FUNCTION control_plane.reference_actor(authority text, principal text)
RETURNS uuid LANGUAGE sql SECURITY DEFINER SET search_path=pg_catalog,control_plane AS $$
    INSERT INTO diagnostic_actor(issuer,subject) VALUES(authority,principal)
    ON CONFLICT(issuer,subject) DO UPDATE SET last_used=clock_timestamp() RETURNING reference
$$;
REVOKE ALL ON FUNCTION control_plane.reference_actor(text,text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION control_plane.reference_actor(text,text) TO intake_query,control_plane_reader;
GRANT SELECT,DELETE ON control_plane.diagnostic_actor TO control_plane_reader;
