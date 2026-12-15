## Test Fixtures

**Records:**
  - **Fixture:** dispatch-provisions \
    **Holds:** the two rules in the field manual, at `specs/field.md` \
    **Snippet:**

      ```markdown
      # Field Manual

      ## Dispatch

      Two wardens must authorize departure before a vehicle can leave the depot. Record the odometer reading after the vehicle returns to the depot.
      ```

  - **Fixture:** mileage-only \
    **Holds:** the field manual after the dispatch approval provision is withdrawn, at `specs/field.md` \
    **Snippet:**

      ```markdown
      # Field Manual

      ## Dispatch

      Record the odometer reading after the vehicle returns to the depot.
      ```

  - **Fixture:** local-dispatch \
    **Holds:** the driver's use of the dispatch rule and a neighboring instruction, at `specs/drivers.md` \
    **Snippet:**

      ```markdown
      # Driver Duties

      The relief driver obtains the wardens' clearance before departure, as `specs/field.md § Dispatch` requires.

      The relief driver records the vehicle's odometer reading before departure.
      ```

  - **Fixture:** dispatch-index \
    **Holds:** a reference sending the reader to the same provision, at `specs/index.md` \
    **Snippet:**

      ```markdown
      # Procedures

      For information about a vehicle leaving the depot, see `specs/field.md § Dispatch`.
      ```

  - **Fixture:** clearance-references \
    **Holds:** a routing instruction, two applications and a mileage instruction, at `specs/clearance.md` \
    **Snippet:**

      ```markdown
      # Clearance

      ## Procedure Index

      See the wardens' departure clearance procedure under `specs/field.md § Dispatch`.

      ## Day Driver

      The driver obtains the wardens' clearance before departure under `specs/field.md § Dispatch`.

      ## Night Driver

      The driver records the mileage when the vehicle returns. The driver obtains the wardens' clearance before departure.

      This clearance requirement is defined in `specs/field.md § Dispatch`.
      ```

  - **Fixture:** grant-comparison \
    **Holds:** target, restatements, changed threshold and related passage, at `specs/grants.md` \
    **Snippet:**

      ```markdown
      # Grants

      ## Release

      Release the grant payment only after two trustees have approved it.

      ## Payment

      The grant can be paid out once two trustees have given their approval.

      The minutes are archived at the end of each calendar year. The grant can be paid out once two trustees have given their approval.

      Release the grant payment only after one trustee has approved it.

      Trustees record a grant payment in the ledger after the money has been transferred.
      ```
