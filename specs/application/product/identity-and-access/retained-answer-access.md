---
technical-specs:
  - specs/application/technical/identity-and-access.md
---

## Retained Answer Access

A saved link lets a Query user return to a question and its answer after signing in again. Query checks access whenever the link is opened.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Original asker?, Current Query access to the original business unit? \
**Default Output:** deny access

| Original asker? | Current Query access to the original business unit? | Access to the saved question and answer |
|---|---|---|
| true | true | allow access |

### Test Scenarios

```gherkin
Scenario: An analyst returns to a saved answer after signing in again.
  Given Ava, a Query user in Snacks, asked a question and saved the answer link
  And Ava still has Query access to Snacks
  When Ava signs in again and opens the link
  Then she can read her original question and answer

Scenario: A colleague in the same business unit follows the link.
  Given Ava, a Query user in Snacks, asked a question
  And Ben is another Query user in Snacks
  When Ben opens the link to Ava's answer through Query
  Then he cannot read her question or answer

Scenario: The original asker loses Query access to the original business unit.
  Given Ava asked a question as a Query user in Snacks and saved the answer link
  And her current Query access covers only Beverages
  When Ava opens the link
  Then she cannot read the saved question or answer
```
