# Database Table Style Guide

## Keys and relationships

Choose the primary key and any additional identity according to the role of the table.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Table Kind

| Table Kind | Primary Key | Additional Identity |
|---|---|---|
| Entity | `bigint GENERATED ALWAYS AS IDENTITY` | For an entity addressed by resource ID, store the unique immutable UUIDv4 exposed by the [`specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries`](/specs/application/technical/rest-api-style-guide.md#requests-and-retries). |
| Shared reference data | `integer GENERATED ALWAYS AS IDENTITY` | Give the domain code a unique constraint within its declared scope. Load by code across environments under the [`specs/application/technical/data-model.md § Core Data Model § Harmonized quantitative foundation`](/specs/application/technical/data-model.md#harmonized-quantitative-foundation). |
| Application enum | Explicit `integer` | Store the enum member name exactly in a required unique `code`. Each consuming language verifies its declared integer/name pairs against the seeded rows. Preserve released numbers, reserve retired numbers and coordinate a rename with its migration. |
| Pure association | Pair of foreign keys | Enforce uniqueness of the pair. An association with its own identity and lifecycle follows the entity convention. |

Use lower snake case for SQL names. For a relationship with one target table in the same database, use a foreign key matching the target key type. Required relationships are non-null. Optional relationships use null for absence. Enforce same-scope relationships with a scoped candidate key and matching foreign key when globally valid IDs could otherwise link rows across scopes. Restrict parent deletion by default. Use cascade for a child owned by that parent when deleting the child is part of the domain operation.

A polymorphic reference stores a target type and a target ID. When the type selects among multiple tables, the pair can be stored without a database foreign key. Document the allowed types, the corresponding target keys, who checks target existence and scope, and what happens when a target is deleted. Apply this exception to the individual reference. Other relationships in the same table can still use ordinary foreign keys.

## Audit stamps

**Reference Key:** Column \
**Required:** Type, Source, Write Rule

| Column | Type | Source | Write Rule |
|---|---|---|---|
| created_at | Required timestamptz | database write instant | Set at insertion and preserve. |
| created_by_id | Required bigint user foreign key | authenticated writer | Set at insertion and preserve. |
| created_on_behalf_of_id | Nullable bigint user foreign key | account represented in authorized execution context | Set at insertion and preserve. A direct write leaves it null. |
| updated_at | Required timestamptz | database write instant | Initialize to created_at. Replace on a material update. |
| updated_by_id | Required bigint user foreign key | authenticated writer | Initialize to created_by_id. Replace on a material update. |
| updated_on_behalf_of_id | Nullable bigint user foreign key | represented account | Initialize from the creation stamp. Replace on a material update, clearing it for a direct write. |

Write the update triple atomically with the business change. An identical retry preserves the complete stamp. Restrict deletion of referenced accounts and resolve user attribution through a durable local user key. The writer supplies its actor explicitly. Creating as user 44 on behalf of 23 writes (44, 23) to both pairs. A subsequent direct update by 23 writes (23, null) to the update pair. Append-only rows carry creation provenance. Required audit events retain the actors for each action, including intervening writes.

### Bootstrap the System account

The initial migration establishes the writer identity for enum seeds.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - enum seed rows

**Output:** none \
**Runs When:**
  - the initial migration initializes the user and enum tables.

| Step | Action |
|---|---|
| 1 | Declare the user identity sequence with `START WITH 2`. |
| 2 | Insert the non-interactive System account at ID 1 using `OVERRIDING SYSTEM VALUE`, setting both actor IDs to 1 and both represented-user IDs to null. |
| 3 | Seed the enum rows with System as the writer. |
| 4 | End |

## Column defaults and time

Choose a boolean default according to what omission means for the domain fact.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Domain Meaning of Omission

| Domain Meaning of Omission | Column Behavior |
|---|---|
| True | Use a required boolean with DEFAULT TRUE. |
| False | Use a required boolean with DEFAULT FALSE. |
| Unspecified for a required two-state fact | Require the writer to supply a boolean value. |
| Unknown is a valid state | Define its representation and how readers interpret it. |

Leave optional foreign keys null when absent. Use timestamptz for instants and date for calendar dates. A write-time default can supply creation time. Source event time and the forecast's vintage come from their domain sources.

## Uniqueness and performance indexes

State which rows participate in each uniqueness rule, the applicable scope and how nulls compare. Use a unique constraint for unconditional uniqueness and a partial unique index when a predicate selects the participating rows. Check enforcement under concurrent writes. Primary keys and unique constraints already provide their enforcing indexes. For every foreign key, assess the referencing columns against joins and parent deletions. Check whether an existing index supports those operations before adding one.

Compare each proposed index with existing key order, predicates and projected columns. For a frequent list query filtered by parent and sorted by event time, a candidate B-tree can start with the parent key followed by event time and the pagination tie-breaker. Consider INCLUDE for narrow values returned by that query. Included columns preserve uniqueness on the key columns alone. Verify index-only performance against actual heap fetches.

For each performance index, retain the query and representative bound values, row counts and value distribution, relevant statistics and execution settings. Compare baseline and candidate plans on those inputs using EXPLAIN (ANALYZE, BUFFERS) for a representative read. Record read benefit, write cost and index size. An existing index that serves the query avoids the cost of another one.
