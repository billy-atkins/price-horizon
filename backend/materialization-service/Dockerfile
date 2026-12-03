FROM mcr.microsoft.com/dotnet/sdk:11.0.100@sha256:df45bb838cf806ad4436aac1bf2246187824dd6b87c7c6d08b35238a33a57112 AS build
WORKDIR /src
COPY global.json Directory.Build.props ./
COPY backend/predict backend/predict
COPY backend/materialization-service backend/materialization-service
RUN dotnet publish backend/materialization-service --configuration Release --output /out
FROM mcr.microsoft.com/dotnet/runtime:11.0.0@sha256:a1e026747b5ad17a2fad8b22437a25aa52ad804a0343a151a17570b0c0eb659e
WORKDIR /app
COPY --from=build /out .
USER $APP_UID
ENTRYPOINT ["dotnet", "PriceHorizon.Materialization.dll"]
