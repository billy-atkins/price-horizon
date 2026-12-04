-- @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Service boundaries
\getenv writer_password MATERIALIZATION_DB_PASSWORD
CREATE ROLE materialization LOGIN PASSWORD :'writer_password';
GRANT USAGE, CREATE ON SCHEMA public TO materialization;
