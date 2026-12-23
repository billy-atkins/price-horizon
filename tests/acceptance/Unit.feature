Feature: Unit administration
  # @app-spec specs/application/product/tenant-administration/data-source-connections.md § Data Source Connections § Test Scenarios
  # @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management § Test Scenarios
  @unit-administration
  Scenario: Registration and connection management are separately scoped
    Given the identity and unit administrators are signed in
    When the administrator registers a unit and enables ScanTrack for demo-unit
    Then ScanTrack is enabled and the new unit requires a separate grant
