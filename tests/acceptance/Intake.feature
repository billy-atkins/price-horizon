@decision-context
Feature: Question clarification
  # @app-spec specs/application/product/answer-engine/decision-context.md § Decision Context § Test Scenarios
  Scenario: An ambiguous question is resubmitted with a current business unit
    Given a signed-in Query user skips the greeting
    When the user asks an ambiguous pricing question
    Then the browser offers the two authorized units
    When the user selects one of those units
    Then Query asks which decision the question concerns
    When the user's Query access is withdrawn before the next choice
    Then the resubmission is denied and audited
