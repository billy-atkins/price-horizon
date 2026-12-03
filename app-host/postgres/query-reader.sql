\getenv reader_password QUERY_DB_PASSWORD
CREATE ROLE forecast_reader NOLOGIN;
CREATE ROLE scheduled_query LOGIN PASSWORD :'reader_password' IN ROLE forecast_reader;
