## Test Fixtures

**Records:**
  - **Fixture:** fares-crossing \
    **Holds:** a file titled Crossings of three sections: Ferry Crossing, declaring a State Machine of a crossing recorded in a fact whose Values list its three states, whose move from moored to sailing has as its Effect `docs/fares.md § Fare Stamp`; Children, a sentence citing `docs/fares.md § Fares [Name: Child Fare]`; and a Facts section declaring the crossing status \
    **Snippet:**

      ````markdown
      # Crossings

      ## Ferry Crossing

      A crossing of the island's ferry, from moored at the north quay to arrived.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Recorded In:** crossing status: `§ Facts [Name: crossing status]` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | moored | at the north quay, taking passengers | true | false |
      | sailing | under way to the mainland | false | false |
      | arrived | tied up on the mainland | false | true |

      **Table Name:** Transitions

      | From | To | Trigger | Effect |
      |---|---|---|---|
      | moored | sailing | the ferry casts off | `docs/fares.md § Fare Stamp` |
      | sailing | arrived | the ferry ties up | none |

      ## Children

      A child crosses at the fare `docs/fares.md § Fares [Name: Child Fare]` gives.

      ## Facts

      **Records:**
        - **Name:** crossing status \
          **Type:** string \
          **Values:** "moored", "sailing", "arrived" \
          **Means:** where the crossing stands
      ````

  - **Fixture:** fares-fares \
    **Holds:** a file titled Fares of three sections: Fare Stamp, declaring an Algorithm setting sold at, whose Runs When cites `docs/crossing.md § Ferry Crossing`; Fares, declaring a Decision Table on age band computing fare, of two rows named Adult Fare and Child Fare; and a Facts section declaring sold at, age band and fare \
    **Snippet:**

      ````markdown
      # Fares

      ## Fare Stamp

      The moment a crossing's fares are taken, recorded as the ferry casts off.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:** none \
      **Output:**
        - sold at

      **Runs When:** `docs/crossing.md § Ferry Crossing`

      | Step | Action |
      |---|---|
      | 1 | Set sold at to now() |
      | 2 | End |

      ## Fares

      What a passenger pays to cross, by their age.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** age band \
      **Computed:** fare

      | Name | age band | fare |
      |---|---|---|
      | Adult Fare | "adult" | 4 |
      | Child Fare | "child" | 2 |

      ## Facts

      **Records:**
        - **Name:** sold at \
          **Type:** date and time \
          **May Be Absent:** true \
          **Means:** when the crossing's fares were taken

        - **Name:** age band \
          **Type:** string \
          **Values:** "adult", "child" \
          **Means:** whether the passenger crosses as an adult or a child

        - **Name:** fare \
          **Type:** number \
          **Means:** what the passenger pays to cross
      ````
