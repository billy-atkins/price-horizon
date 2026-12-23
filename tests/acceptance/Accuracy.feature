Feature: Forecast accuracy
  # @app-spec specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy § Test Scenarios
  @forecast-accuracy
  Scenario: Receipt status follows the selected delivery
    Given two deliveries share one forecast and only the first is confirmed
    When a unit administrator checks the retained deliveries
    Then late confirmation changes a fresh report and other units remain private
