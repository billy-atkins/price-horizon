## Form Templates

A form template holds a form's parts for the step that fills it. The form is then copied rather than recalled. A skill's form templates and the core canon's take one form:
- A form template is a file of its own. Its name is that of the form it holds, with `-form-template` ending the name before its extension. See example [`§ Form Templates § Example of naming a design document template`](#example-of-naming-a-design-document-template). A reader listing its folder then tells a form template from instructions or specs without opening it.
- Its first placeholder cites the section stating the form it holds. It holds the form's parts in the order that section gives. Each part has a placeholder.
- A placeholder is a token in braces, citing the rule or the record type that defines its part. For a value, the token says what kind of value replaces it. For an optional section, the token says when to keep the section. The braces go with the token, whether a value replaces it or a kept section drops it. See example [`§ Form Templates § Example of replacing a placeholder`](#example-of-replacing-a-placeholder).
- It is read at the step that fills it, as [`specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure`](/specs/methodology/scope/progressive-disclosure.md#progressive-disclosure) has an agent load what a step needs.
- It leaves each rule setting the form to that rule's home.

A skill keeps its form templates among its instruction files ([`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill`](/specs/methodology/skills/authoring-a-skill.md#authoring-a-skill)). A form template in the core canon is a file unit of its own ([`specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes`](/specs/methodology/spec-placement/where-a-file-goes.md#where-a-file-goes)).

### Check Reference

[`specs/methodology/rule-checks/form-templates.md § Form Templates`](/specs/methodology/rule-checks/form-templates.md#form-templates)

### Example of replacing a placeholder

#### Example Introductions

**Records:**
  - **Name:** replacing-a-placeholder \
    **Purpose:** Example to follow \
    **Expected Behavior:** Replace the token and both braces with the value.

#### Specimen

The form template lays the field out:

```
**Status:** {the parcel's state (`parcel-form.md § A Parcel`)}
```

The filled form holds:

```
**Status:** dispatched
```

### Example of naming a design document template

#### Example Introductions

**Records:**
  - **Name:** naming-a-design-document-template \
    **Purpose:** Example to follow \
    **Expected Behavior:** Give a form template its suffix before the extension.

#### Specimen

`design-document-form-template.md`
