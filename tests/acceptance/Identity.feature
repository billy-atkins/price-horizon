Feature: Manage claim mappings
  # @app-spec specs/application/product/identity-and-access/identity-administration.md § Identity Administration § Test Scenarios
  @identity-administration
  Scenario: An Identity admin changes access while the analyst stays signed in
    Given an Identity admin and a Query user with one unit are signed in
    Then the analyst cannot administer grants
    When the administrator moves the only Query grant to demo-unit
    Then the analyst can ask a question with only demo-unit access
    When the administrator grants other-unit through an independent group
    Then the person asserting both groups can ask with both units
    When the administrator withdraws the demo-unit grant
    Then the person asserting both groups can ask with only other-unit access
    And the unmapped analyst is denied on the next question
