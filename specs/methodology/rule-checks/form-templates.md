## Form Templates

**Rule.** [`specs/methodology/scope/form-templates.md § Form Templates`](/specs/methodology/scope/form-templates.md#form-templates)

### Script Checks

**Records:**
  - **Name:** form-template-in-its-form \
    **Tests:** each form template, a skill's and the core canon's, cites a section in its first placeholder. That section holds the form's table of parts, keyed by `Part`, `Section` or `Field`. Each heading the form template lays out, outside a fence, is the heading of a part that table gives. Where the table gives no heading of that level, the section's words name it. Where the table gives fields, each field under the title is one of them. The parts stand in the table's order. Each field the form template lays out, with a placeholder citing a record type's section, is a field that type declares. The fields stand in the type's order \
    **Reads:**
      - `canon-specs`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--check-scope`
