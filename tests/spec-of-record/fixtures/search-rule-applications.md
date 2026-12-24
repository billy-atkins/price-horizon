## Test Fixtures

**Records:**
  - **Fixture:** dispatch-provisions \
    **Holds:** a field manual whose section Dispatch holds one paragraph of two rules: two wardens authorize a departure, and the odometer is read after the return \
    **Snippet:**

      ```markdown
      # Field Manual

      ## Dispatch

      Two wardens must authorize departure before a vehicle can leave the depot. Record the odometer reading after the vehicle returns to the depot.
      ```

  - **Fixture:** mileage-only \
    **Holds:** a field manual whose section Dispatch holds one rule: the odometer is read after the return \
    **Snippet:**

      ```markdown
      # Field Manual

      ## Dispatch

      Record the odometer reading after the vehicle returns to the depot.
      ```

  - **Fixture:** local-dispatch \
    **Holds:** driver duties of two rules: the relief driver obtains the wardens' clearance, citing `specs/field.md § Dispatch`, and reads the odometer before departure, citing nothing \
    **Snippet:**

      ```markdown
      # Driver Duties

      The relief driver obtains the wardens' clearance before departure, as `specs/field.md § Dispatch` requires.

      The relief driver records the vehicle's odometer reading before departure.
      ```

  - **Fixture:** dispatch-index \
    **Holds:** a page of procedures whose one sentence sends the reader to `specs/field.md § Dispatch` \
    **Snippet:**

      ```markdown
      # Procedures

      For information about a vehicle leaving the depot, see `specs/field.md § Dispatch`.
      ```

  - **Fixture:** clearance-references \
    **Holds:** a page on clearance of three sections: an index sending the reader to `specs/field.md § Dispatch`, a day driver obtaining the wardens' clearance under it, and a night driver recording the mileage and obtaining that clearance, the citation in a sentence after \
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
    **Holds:** a page on grants: a rule releasing a payment once two trustees approve it, that rule in other words twice, once after a sentence on the minutes, a rule releasing a payment once one trustee approves it, and a sentence on recording a payment in the ledger \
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
