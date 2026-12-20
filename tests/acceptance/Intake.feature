Feature: Question clarification and delivery
  # @app-spec specs/application/product/answer-engine/decision-context.md § Decision Context § Test Scenarios
  @decision-context
  Scenario: An ambiguous question is resubmitted with a current business unit
    Given a signed-in Query user skips the greeting
    When the user asks an ambiguous pricing question
    Then the browser offers the two authorized units
    When the user selects one of those units
    Then Query asks which decision the question concerns
    When the user's Query access is withdrawn before the next choice
    Then the resubmission is denied and audited

  # @app-spec specs/application/product/identity-and-access/retained-answer-access.md § Retained Answer Access § Test Scenarios
  # @app-spec specs/application/product/trust-and-explainability/degraded-answer-behavior.md § Degraded Answer Behavior § Test Scenarios
  # @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Delivery confirmation
  # @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Narrative rendering
  @retained-answer-access @degraded-answer-behavior
  Scenario: A signed-in user receives and reopens a forecast with its evidence
    Given a signed-in Query user skips the greeting
    And a forecast is available for the demo market
    When the user requests a forecast and reopens its saved link
    Then the original comparison, confidence and wording remain visible
    When the user asks again after narration becomes unavailable
    Then the saved fallback keeps the figures and evidence
