FROM mcr.microsoft.com/dotnet/sdk:11.0.101@sha256:2a660309f71c98a08ed4f643fa97af262918c1ceb692121c05b08ad9b5e36e01 AS build
WORKDIR /src
COPY global.json Directory.Build.props ./
COPY backend/predict backend/predict
COPY backend/materialization-service backend/materialization-service
RUN dotnet publish backend/materialization-service --configuration Release --output /out
FROM mcr.microsoft.com/dotnet/runtime:11.0.1@sha256:2fc7f5d84632998be6127d62c7dc5ce1957153f2a2ef2ad005bee59143c5d41a
WORKDIR /app
COPY --from=build /out .
USER $APP_UID
ENTRYPOINT ["dotnet", "PriceHorizon.Materialization.dll"]
