-- @app-spec specs/application/technical/data-model.md § Core Data Model § Reference and Master Data § IdP Claim Mapping
-- @app-spec specs/application/technical/identity-and-access.md § Platform admin access
-- Run once on a new or retained database. Never recreate a withdrawn bootstrap grant.
SELECT to_regclass('control_plane.mapping_revision') IS NULL AS initialize_mappings \gset
\if :initialize_mappings
ALTER TABLE control_plane.unit_claim_mapping
    ALTER COLUMN business_unit_id DROP NOT NULL,
    ADD COLUMN IF NOT EXISTS installation_permission text;
ALTER TABLE control_plane.unit_claim_mapping ADD CONSTRAINT valid_grant CHECK (
    CASE WHEN business_unit_id IS NOT NULL THEN
        role IN ('query_user','control_plane_admin') AND installation_permission IS NULL
    WHEN role = 'control_plane_admin' THEN installation_permission IS NOT DISTINCT FROM 'register_business_unit'
    ELSE role IN ('identity_admin','platform_admin') AND installation_permission IS NULL END
);
CREATE UNIQUE INDEX installation_grant ON control_plane.unit_claim_mapping
    (claim_value, role, installation_permission) NULLS NOT DISTINCT WHERE business_unit_id IS NULL;
INSERT INTO control_plane.unit_claim_mapping
    (claim_value,role,created_by_issuer,created_by_subject,updated_by_issuer,updated_by_subject)
SELECT claim, kind, 'local-installation', 'system', 'local-installation', 'system'
FROM (SELECT operator_group, 'platform_admin' FROM control_plane.support_permission
      UNION ALL SELECT 'local-identity-admins','identity_admin') AS bootstrap(claim,kind);
ALTER TABLE control_plane.support_permission DROP COLUMN operator_group;
ALTER TABLE control_plane.support_session ADD COLUMN IF NOT EXISTS platform_grants uuid[];
DELETE FROM control_plane.support_session WHERE platform_grants IS NULL;
ALTER TABLE control_plane.support_session ALTER COLUMN platform_grants SET NOT NULL;

-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries § Operation replay
CREATE TABLE control_plane.mapping_revision (
    singleton boolean PRIMARY KEY DEFAULT true CHECK (singleton),
    revision uuid NOT NULL DEFAULT gen_random_uuid(),
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL, created_by_subject text NOT NULL,
    updated_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    updated_by_issuer text NOT NULL, updated_by_subject text NOT NULL
);
INSERT INTO control_plane.mapping_revision
    (created_by_issuer,created_by_subject,updated_by_issuer,updated_by_subject)
VALUES ('local-installation','system','local-installation','system');
CREATE TABLE control_plane.mapping_operation (
    issuer text NOT NULL, subject text NOT NULL, operation uuid NOT NULL,
    request jsonb NOT NULL, result uuid NOT NULL,
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL, created_by_subject text NOT NULL,
    PRIMARY KEY (issuer, subject, operation)
);

-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
CREATE TABLE control_plane.mapping_audit (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    resource_id uuid NOT NULL UNIQUE DEFAULT gen_random_uuid(),
    revision uuid NOT NULL,
    business_unit_id integer REFERENCES control_plane.business_unit(id),
    occurred_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    actor_issuer text NOT NULL, actor_subject text NOT NULL,
    actor_role text NOT NULL DEFAULT 'identity_admin',
    action_type text NOT NULL DEFAULT 'configuration_changed',
    outcome text NOT NULL DEFAULT 'success',
    changed_field text NOT NULL DEFAULT 'IdP claim mapping',
    previous_value text, new_value text,
    created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
    created_by_issuer text NOT NULL, created_by_subject text NOT NULL,
    UNIQUE NULLS NOT DISTINCT (revision, business_unit_id)
);
\endif

-- @app-spec specs/application/product/identity-and-access/identity-administration.md § Identity Administration
-- @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit scope
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Recorded changes
-- @app-spec specs/application/technical/data-model.md § Core Data Model § Reference and Master Data § IdP Claim Mapping
-- @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
-- @app-spec specs/application/technical/identity-and-access.md § Platform admin access
-- @app-spec specs/application/technical/identity-and-access.md § Writer identity
-- @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries § Operation replay
CREATE OR REPLACE FUNCTION control_plane.edit_mapping(
    principal_issuer text, principal_subject text, asserted_groups text[], operation_key uuid, edit jsonb)
RETURNS text LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, control_plane, pg_temp AS $$
DECLARE
    current_revision uuid;
    next_revision uuid := gen_random_uuid();
    saved mapping_operation;
    prior unit_claim_mapping;
    replacement unit_claim_mapping;
    unit_id integer;
    prior_code text;
    action text := edit->>'action';
BEGIN
    -- Order mapping changes with support sign-in and the delivery of protected responses.
    PERFORM pg_advisory_xact_lock(18480,12);
    SELECT revision INTO STRICT current_revision FROM mapping_revision FOR UPDATE;
    IF NOT EXISTS (SELECT FROM unit_claim_mapping WHERE role='identity_admin'
        AND business_unit_id IS NULL AND claim_value=ANY(asserted_groups)) THEN RETURN 'denied'; END IF;
    SELECT * INTO saved FROM mapping_operation WHERE issuer=principal_issuer
        AND subject=principal_subject AND operation=operation_key;
    IF FOUND THEN
        IF saved.request <> edit THEN RETURN 'conflict'; END IF;
        RETURN saved.result::text;
    END IF;
    IF current_revision IS DISTINCT FROM (edit->>'revision')::uuid THEN RETURN 'conflict'; END IF;

    IF action IN ('correct','withdraw') THEN
        SELECT * INTO prior FROM unit_claim_mapping WHERE resource_id=(edit->>'resourceId')::uuid FOR UPDATE;
        IF NOT FOUND THEN RETURN 'conflict'; END IF;
        SELECT code INTO prior_code FROM business_unit WHERE id=prior.business_unit_id;
    END IF;
    IF edit->>'businessUnit' IS NOT NULL THEN
        SELECT id INTO unit_id FROM business_unit WHERE code=edit->>'businessUnit';
        IF NOT FOUND THEN RETURN 'invalid'; END IF;
    END IF;
    IF action='withdraw' THEN
        DELETE FROM unit_claim_mapping WHERE id=prior.id;
    ELSIF action='grant' THEN
        INSERT INTO unit_claim_mapping (claim_value, role, business_unit_id, installation_permission,
            created_by_issuer, created_by_subject, updated_by_issuer, updated_by_subject)
        VALUES (edit->>'claimValue', edit->>'role', unit_id, edit->>'installationPermission',
            principal_issuer, principal_subject, principal_issuer, principal_subject) RETURNING * INTO replacement;
    ELSIF action='correct' THEN
        IF (prior.claim_value,prior.role,prior.business_unit_id,prior.installation_permission)
            IS NOT DISTINCT FROM (edit->>'claimValue',edit->>'role',unit_id,edit->>'installationPermission')
            THEN RETURN 'conflict'; END IF;
        UPDATE unit_claim_mapping SET claim_value=edit->>'claimValue', role=edit->>'role',
            business_unit_id=unit_id, installation_permission=edit->>'installationPermission',
            updated_at=clock_timestamp(), updated_by_issuer=principal_issuer, updated_by_subject=principal_subject
        WHERE id=prior.id RETURNING * INTO replacement;
    ELSE RETURN 'invalid';
    END IF;

    IF prior.role='platform_admin' THEN
        DELETE FROM support_session WHERE platform_grants=ARRAY[prior.resource_id];
        UPDATE support_session SET platform_grants=array_remove(platform_grants, prior.resource_id)
            WHERE prior.resource_id=ANY(platform_grants);
    END IF;

    INSERT INTO mapping_audit (revision,business_unit_id,actor_issuer,actor_subject,created_by_issuer,
        created_by_subject,previous_value,new_value)
    SELECT next_revision,scope,principal_issuer,principal_subject,principal_issuer,principal_subject,
        CASE WHEN prior.id IS NOT NULL AND prior.business_unit_id IS NOT DISTINCT FROM scope THEN
            jsonb_build_object('claimValue',prior.claim_value,'role',prior.role,'businessUnit',prior_code,
                'installationPermission',prior.installation_permission)::text END,
        CASE WHEN replacement.id IS NOT NULL AND replacement.business_unit_id IS NOT DISTINCT FROM scope THEN
            jsonb_build_object('claimValue',replacement.claim_value,'role',replacement.role,'businessUnit',edit->>'businessUnit',
                'installationPermission',replacement.installation_permission)::text END
    FROM (SELECT prior.business_unit_id AS scope WHERE prior.id IS NOT NULL
          UNION SELECT replacement.business_unit_id WHERE replacement.id IS NOT NULL) scopes;
    UPDATE mapping_revision SET revision=next_revision, updated_at=clock_timestamp(),
        updated_by_issuer=principal_issuer, updated_by_subject=principal_subject;
    INSERT INTO mapping_operation(issuer,subject,operation,request,result,created_by_issuer,created_by_subject)
        VALUES(principal_issuer,principal_subject,operation_key,edit,next_revision,principal_issuer,principal_subject);
    RETURN next_revision::text;
END $$;
REVOKE ALL ON FUNCTION control_plane.edit_mapping(text,text,text[],uuid,jsonb) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION control_plane.edit_mapping(text,text,text[],uuid,jsonb) TO control_plane_reader;
GRANT SELECT ON control_plane.mapping_revision TO control_plane_reader;
