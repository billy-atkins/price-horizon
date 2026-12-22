-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes
CREATE TABLE IF NOT EXISTS control_plane.routing_source (
    singleton boolean PRIMARY KEY DEFAULT true CHECK (singleton),
    revision bigint NOT NULL DEFAULT 0 CHECK (revision >= 0),
    routes jsonb NOT NULL DEFAULT '[]',
    air_gapped boolean NOT NULL DEFAULT false
);

-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes
CREATE TABLE IF NOT EXISTS control_plane.routing_revision (
    revision bigint PRIMARY KEY CHECK (revision > 0),
    routes jsonb NOT NULL,
    accepted_at timestamptz NOT NULL DEFAULT clock_timestamp()
);

-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes
-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § Routing revision history
CREATE TABLE IF NOT EXISTS control_plane.routing_progress (
    singleton boolean PRIMARY KEY DEFAULT true CHECK (singleton),
    acknowledged bigint NOT NULL CHECK (acknowledged >= 0),
    first_use boolean NOT NULL
);

-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes
-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § Routing revision history
CREATE TABLE IF NOT EXISTS control_plane.routing_checkpoint (
    singleton boolean PRIMARY KEY DEFAULT true CHECK (singleton),
    revision bigint NOT NULL CHECK (revision >= 0),
    routes jsonb
);

-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § Routing revision history
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Recorded changes
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/identity-and-access.md § Writer identity
CREATE TABLE IF NOT EXISTS control_plane.routing_audit (
    created_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    created_by_issuer text NOT NULL DEFAULT 'local-installation',
    created_by_subject text NOT NULL DEFAULT 'system',
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    actor text NOT NULL DEFAULT 'system' CHECK (actor = 'system'),
    actor_role text NOT NULL DEFAULT 'client_infrastructure' CHECK (actor_role = 'client_infrastructure'),
    action_type text NOT NULL DEFAULT 'frontier_models_changed' CHECK (action_type = 'frontier_models_changed'),
    business_unit_id bigint CHECK (business_unit_id IS NULL),
    occurred_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    routing_revision bigint UNIQUE,
    baseline boolean NOT NULL,
    previous_value jsonb,
    new_value jsonb NOT NULL
);
