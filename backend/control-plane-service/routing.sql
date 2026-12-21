-- @app-spec specs/application/product/platform-and-compliance-operations/deployment-topology.md § Deployment Topology § Frontier Models
-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes
-- @app-spec specs/application/technical/model-registry.md § Model registry
-- The database owner represents customer infrastructure. No application role can publish.
CREATE OR REPLACE FUNCTION control_plane.publish_routes(requested jsonb) RETURNS bigint
LANGUAGE plpgsql SET search_path = pg_catalog, control_plane AS $$
DECLARE
    ordered jsonb;
    item jsonb;
    next_revision bigint;
BEGIN
    IF jsonb_typeof(requested) IS DISTINCT FROM 'array' THEN
        RAISE EXCEPTION 'Expected a complete route set';
    END IF;
    FOR item IN SELECT value FROM jsonb_array_elements(requested) LOOP
        IF (jsonb_typeof(item) = 'object'
            AND item - ARRAY['kind','provider','version'] = '{}'::jsonb
            AND item->>'kind' IN ('reasoning','extraction','narration')
            AND jsonb_typeof(item->'provider') = 'string'
            AND item->>'provider' ~ '^[a-zA-Z][a-zA-Z0-9_-]{0,62}$'
            AND item->>'version' ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$'
            AND (item->>'version')::date IS NOT NULL) IS NOT TRUE THEN
            RAISE EXCEPTION 'Invalid external route';
        END IF;
    END LOOP;
    SELECT coalesce(jsonb_agg(value ORDER BY value->>'kind'), '[]') INTO ordered
    FROM jsonb_array_elements(requested)
    HAVING count(*) = count(DISTINCT value->>'kind');
    IF ordered IS NULL THEN RAISE EXCEPTION 'Repeated call kind'; END IF;

    PERFORM pg_advisory_xact_lock(18480, 13);
    UPDATE routing_source SET revision = revision + 1, routes = ordered
    RETURNING revision INTO STRICT next_revision;
    INSERT INTO routing_revision(revision, routes) VALUES (next_revision, ordered);
    RETURN next_revision;
END $$;
REVOKE ALL ON FUNCTION control_plane.publish_routes(jsonb) FROM PUBLIC;

-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes
-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § Routing revision history
-- Import only during initial migration. A null prior set is unknown, never an implicit withdrawal.
CREATE OR REPLACE FUNCTION control_plane.migrate_routes(first_use boolean, current_choice jsonb) RETURNS void
LANGUAGE plpgsql SET search_path = pg_catalog, control_plane AS $$
DECLARE prior jsonb;
BEGIN
    PERFORM pg_advisory_xact_lock(18480, 13);
    IF EXISTS (SELECT FROM routing_source) THEN RAISE EXCEPTION 'Already initialized'; END IF;
    SELECT new_value INTO prior FROM routing_audit ORDER BY id DESC LIMIT 1;
    IF NOT FOUND AND first_use THEN prior := '[]'; END IF;
    INSERT INTO routing_source DEFAULT VALUES;
    INSERT INTO routing_progress(singleton, acknowledged, first_use) VALUES (true, 0, ($1 AND prior = '[]') IS TRUE)
    ON CONFLICT (singleton) DO UPDATE SET acknowledged=0, first_use=excluded.first_use;
    INSERT INTO routing_checkpoint(revision, routes) VALUES (0, prior);
    PERFORM publish_routes(current_choice);
END $$;
REVOKE ALL ON FUNCTION control_plane.migrate_routes(boolean, jsonb) FROM PUBLIC;

-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes
-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § Routing revision history
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Recorded changes
CREATE OR REPLACE FUNCTION control_plane.reconcile_routes() RETURNS void
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, control_plane, pg_temp AS $$
DECLARE
    checkpoint routing_checkpoint%ROWTYPE;
    target bigint;
    observed jsonb;
    unknown_prior boolean;
BEGIN
    PERFORM pg_advisory_xact_lock(18480, 14);
    -- A position alone cannot authorize dispatch. Without the old route set,
    -- the next complete revision establishes a baseline unless first use is certain.
    INSERT INTO routing_checkpoint(revision, routes)
    SELECT acknowledged, CASE WHEN first_use AND acknowledged=0 THEN '[]'::jsonb END
    FROM routing_progress
    ON CONFLICT DO NOTHING;
    SELECT * INTO STRICT checkpoint FROM routing_checkpoint FOR UPDATE;
    SELECT revision INTO STRICT target FROM routing_source;
    WHILE checkpoint.revision < target LOOP
        SELECT routes INTO STRICT observed FROM routing_revision WHERE revision = checkpoint.revision + 1;
        unknown_prior := checkpoint.routes IS NULL OR EXISTS (
            SELECT FROM jsonb_array_elements(checkpoint.routes) r
            WHERE nullif(r->>'provider','') IS NULL OR
                  (r->>'version' ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$'
                   AND pg_input_is_valid(r->>'version', 'date')) IS NOT TRUE);
        IF unknown_prior OR checkpoint.routes IS DISTINCT FROM observed THEN
            INSERT INTO routing_audit(routing_revision, baseline, previous_value, new_value)
            VALUES (checkpoint.revision + 1, unknown_prior, checkpoint.routes, observed);
        END IF;
        UPDATE routing_checkpoint SET revision = revision + 1, routes = observed RETURNING * INTO checkpoint;
    END LOOP;
    INSERT INTO routing_progress(singleton, acknowledged, first_use)
    VALUES (true, checkpoint.revision, false)
    ON CONFLICT (singleton) DO UPDATE SET acknowledged=excluded.acknowledged, first_use=false
    WHERE routing_progress.acknowledged < excluded.acknowledged;
END $$;
REVOKE ALL ON FUNCTION control_plane.reconcile_routes() FROM PUBLIC;
GRANT EXECUTE ON FUNCTION control_plane.reconcile_routes() TO control_plane_reader;

-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § External call authorization
CREATE OR REPLACE FUNCTION control_plane.guard_route_change() RETURNS trigger
LANGUAGE plpgsql AS $$
BEGIN
    PERFORM pg_advisory_xact_lock(18480, 13);
    RETURN NULL;
END $$;
CREATE OR REPLACE TRIGGER guard_route_change BEFORE UPDATE OR DELETE ON control_plane.routing_source
    FOR EACH STATEMENT EXECUTE FUNCTION control_plane.guard_route_change();

-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § External call authorization
CREATE OR REPLACE VIEW control_plane.confirmed_routes AS
SELECT s.revision, s.routes
FROM control_plane.routing_source s JOIN control_plane.routing_checkpoint c
ON s.revision = c.revision AND s.routes = c.routes
WHERE NOT s.air_gapped;
GRANT USAGE ON SCHEMA control_plane TO materialization;
GRANT SELECT ON control_plane.confirmed_routes TO intake_query, materialization;

-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane
-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes
GRANT SELECT ON control_plane.routing_source TO control_plane_reader;
