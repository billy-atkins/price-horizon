-- @app-spec specs/application/product/platform-and-compliance-operations/versioned-upgrades.md § Versioned Upgrades
-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Audit log purge
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Release activation
-- Run as local infrastructure against an isolated bootstrap database before starting workers.
BEGIN;
DO $test$
DECLARE a uuid:=gen_random_uuid(); b uuid:=gen_random_uuid(); c uuid:=gen_random_uuid(); d uuid:=gen_random_uuid(); response jsonb;
BEGIN
    INSERT INTO control_plane.election(attempt,package,expected_revision,models,routing_revision,operator_issuer,operator_subject,managed)
    SELECT t,p,v.revision,v.models||'{"interpreter":"qwen2.5:0.5b"}'::jsonb,r.revision,'local-installation',session_user,false
    FROM control_plane.installed_versions v, control_plane.routing_source r, (VALUES(a,b),(c,d)) attempts(t,p);
    ASSERT control_plane.activate(a,d) IS NULL;
    ASSERT control_plane.activate(a,b)->>'outcome'='pending';
    INSERT INTO control_plane.staged_artifact
    SELECT b,key,value FROM control_plane.election e, jsonb_each_text(e.models) WHERE attempt=a;
    ASSERT control_plane.activate(a,b)->>'outcome'='pending';
    INSERT INTO control_plane.staged_artifact SELECT b,'application',application_version FROM control_plane.installed_versions;
    response:=control_plane.activate(a,b);
    ASSERT response->>'outcome'='success';
    ASSERT response#>>'{versions,applicationVersion}'='local-query-1';
    ASSERT control_plane.activate(c,d)->>'outcome'='failure';
    ASSERT NOT control_plane.activate(c,d) ? 'versions';
    ASSERT (SELECT count(*) FROM control_plane.operation_event WHERE origin_key=a::text)=1;
    DELETE FROM control_plane.operation_event WHERE origin_key=a::text;
    ASSERT control_plane.activate(a,b)=response;
    ASSERT NOT EXISTS(SELECT FROM control_plane.operation_event WHERE origin_key=a::text);
END $test$;
INSERT INTO control_plane.refresh_request(request_id,unit,created_at,created_by_issuer,created_by_subject)
SELECT gen_random_uuid(),'demo-unit',now()-age,'test','operator' FROM (VALUES(interval '30 months'),(interval '13 months')) age(age);
DO $test$
BEGIN
    ASSERT control_plane.purge_next();
    ASSERT control_plane.purge_next();
    ASSERT control_plane.raise_retention(24,'support','test');
    ASSERT NOT control_plane.raise_retention(12,'support','test');
    WHILE control_plane.purge_next() LOOP END LOOP;
    ASSERT (SELECT count(*) FROM control_plane.history WHERE actor_subject='operator')=1;
    ASSERT (SELECT count(*) FROM control_plane.history WHERE action_type='retention_purge')=1;
    ASSERT (SELECT cutoff>now()-interval '13 months' FROM control_plane.history_policy);
END $test$;
ROLLBACK;

-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Release activation
-- @app-spec specs/application/technical/identity-and-access.md § Platform admin access
BEGIN;
UPDATE control_plane.support_permission SET enabled=true;
INSERT INTO control_plane.support_session(digest,generation,issuer,subject,expires_at,platform_grants)
SELECT key,generation,'auth',principal,now()+interval '10 minutes','{}'
FROM control_plane.support_permission CROSS JOIN (VALUES('authorized'::bytea,'operator'),('other'::bytea,'another-operator')) x(key,principal);
INSERT INTO control_plane.election(attempt,package,expected_revision,models,routing_revision,operator_issuer,operator_subject,managed)
SELECT gen_random_uuid(),gen_random_uuid(),v.revision,v.models||'{"interpreter":"qwen2.5:0.5b"}'::jsonb,r.revision,'auth','operator',true
FROM control_plane.installed_versions v,control_plane.routing_source r;
INSERT INTO control_plane.staged_artifact SELECT package,key,value FROM control_plane.election, jsonb_each_text(models);
INSERT INTO control_plane.staged_artifact SELECT package,'application',v.application_version FROM control_plane.election,control_plane.installed_versions v;
ALTER TABLE control_plane.operation_event ADD CONSTRAINT test_rollback CHECK (action_type <> 'upgrade') NOT VALID;
DO $test$
DECLARE a uuid; b uuid;
BEGIN
    SELECT attempt,package INTO STRICT a,b FROM control_plane.election;
    ASSERT control_plane.activate(a,b,'other') IS NULL;
    ASSERT control_plane.activate(a,b) IS NULL;
    BEGIN
        PERFORM control_plane.activate(a,b,'authorized');
        RAISE EXCEPTION 'failed to roll back';
    EXCEPTION WHEN check_violation THEN NULL;
    END;
    ASSERT (SELECT revision=0 FROM control_plane.installed_versions);
    ASSERT NOT EXISTS(SELECT FROM control_plane.activation);
    ALTER TABLE control_plane.operation_event DROP CONSTRAINT test_rollback;
    ASSERT control_plane.activate(a,b,'authorized')->>'outcome'='success';
    ASSERT control_plane.activate(a,b,'other') IS NULL;
    UPDATE control_plane.support_permission SET enabled=false;
    ASSERT control_plane.activate(a,b,'authorized') IS NULL;
    ASSERT NOT control_plane.record_view('authorized','audit');
    ASSERT (SELECT count(*) FROM control_plane.operation_event WHERE action_type='upgrade')=1;
END $test$;
ROLLBACK;
SELECT 'managed identity, rollback and revocation passed';

-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Audit log purge
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Audit readers
BEGIN;
DO $test$
DECLARE f bigint; d bigint; unit integer;
BEGIN
    SELECT id INTO unit FROM control_plane.business_unit WHERE code='demo-unit';
    INSERT INTO query_intake.forecast_reference(forecast_id,publication_id,created_by_issuer,created_by_subject)
    VALUES(gen_random_uuid(),gen_random_uuid(),'local-installation','test') RETURNING id INTO f;
    INSERT INTO query_intake.delivered_answer(resource_id,effective_price_forecast_id,representation,created_by_issuer,created_by_subject)
    VALUES(gen_random_uuid(),f,'{"renderedNarrative":"test","requestedMarket":"Texas"}','test','writer') RETURNING id INTO d;
    INSERT INTO query_intake.question_audit(occurred_at,issuer,subject,business_unit_id,outcome,delivered_answer_id,created_by_issuer,created_by_subject)
    VALUES(now()-interval '13 months','auth','actor',unit,'answer_produced',d,'test','writer');
    INSERT INTO query_intake.delivery_receipt(delivered_answer_id,created_at,created_by_issuer,created_by_subject)
    VALUES(d,now()-interval '13 months','test','writer');
    ASSERT (SELECT count(*) FROM control_plane.history WHERE delivery=d AND received IS NOT NULL)=1;
    WHILE control_plane.purge_next() LOOP END LOOP;
    ASSERT NOT EXISTS(SELECT FROM query_intake.delivery_receipt WHERE delivered_answer_id=d);
    ASSERT NOT EXISTS(SELECT FROM query_intake.delivered_answer WHERE id=d);
    ASSERT NOT EXISTS(SELECT FROM control_plane.history WHERE delivery=d);
    ASSERT EXISTS(SELECT FROM query_intake.forecast_reference WHERE id=f);
    ASSERT NOT EXISTS(SELECT FROM query_intake.accuracy_history WHERE purged_through IS NULL);
END $test$;
ROLLBACK;
SELECT 'purge removed question, delivery and receipt, leaving forecast';
