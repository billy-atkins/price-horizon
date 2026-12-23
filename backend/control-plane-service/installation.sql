-- @app-spec specs/application/technical/identity-and-access.md § Platform admin access
CREATE TABLE control_plane.support_permission (
    singleton boolean PRIMARY KEY DEFAULT true CHECK (singleton),
    enabled boolean NOT NULL DEFAULT false,
    generation bigint CHECK (generation > 0),
    operator_group text NOT NULL
);

-- @app-spec specs/application/technical/identity-and-access.md § Platform admin access
CREATE FUNCTION control_plane.change_support() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
    PERFORM pg_advisory_xact_lock(18480, 12);
    IF OLD.enabled AND NOT NEW.enabled THEN
        NEW.generation := OLD.generation + 1;
    END IF;
    RETURN NEW;
END $$;

CREATE TRIGGER support_changed BEFORE UPDATE ON control_plane.support_permission
    FOR EACH ROW EXECUTE FUNCTION control_plane.change_support();

-- @app-spec specs/application/technical/identity-and-access.md § Platform admin access
CREATE TABLE control_plane.support_session (
    digest bytea PRIMARY KEY,
    generation bigint NOT NULL,
    issuer text NOT NULL,
    subject text NOT NULL,
    platform_grants uuid[] NOT NULL,
    expires_at timestamptz NOT NULL
);

-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane
CREATE TABLE control_plane.installed_versions (
    singleton boolean PRIMARY KEY DEFAULT true CHECK (singleton),
    application_version text NOT NULL,
    models jsonb NOT NULL
);

-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
-- @app-spec specs/application/technical/identity-and-access.md § Platform admin access
-- @app-spec specs/application/technical/identity-and-access.md § Writer identity
CREATE TABLE control_plane.support_audit (
    created_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    created_by_issuer text NOT NULL, created_by_subject text NOT NULL,
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    occurred_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    issuer text NOT NULL,
    subject text NOT NULL,
    action_type text NOT NULL CHECK (action_type IN ('diagnostic support session', 'pinned_versions_viewed')),
    generation bigint NOT NULL
);

-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes
\i /opt/routing-schema.sql
