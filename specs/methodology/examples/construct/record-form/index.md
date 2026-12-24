# Spec of Record: Record types and their records, Worked Examples

**Reference Key:** File \
**Required:** Description

| File | Description |
|---|---|
| `depot-assets.md` | An abstract Asset type and the types extending it. Vehicle adds fields of its own, and Pallet Rack adds none. Each has a record section, and no section is titled with the abstract type's Plural Name |
| `employees.md` | An Employee type whose optional Direct Reports field holds a list of Employee records. The records nest as a tree, each employee once, beneath their manager |
| `inspection-reports.md` | An inspection report's record type. One field holds a record of another type, and one holds a list of records. A nested record ends with a list of plain items. A report holds more than one list, in the order its type gives them |
| `work-order-statuses.md` | A work order's statuses, a closed set a product spec defines. A fact takes its values from the set, and a workflow draws on it |
