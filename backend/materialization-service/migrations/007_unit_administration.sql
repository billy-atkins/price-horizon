-- @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management
CREATE VIEW current_competitor AS
SELECT DISTINCT u.unit_code AS code, c.competitor
FROM publication_unit u JOIN required_forecast_cells c ON c.publication_id=u.current_publication;
GRANT SELECT ON current_competitor TO control_plane_reader;
