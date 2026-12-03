FROM ghcr.io/astral-sh/uv:0.13.10 AS uv
FROM python:3.15.2-slim
COPY --from=uv /uv /usr/local/bin/uv
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project
COPY fixtures.py service.py ./
COPY fixtures ./fixtures
USER 65532:65532
EXPOSE 8080
CMD ["/app/.venv/bin/uvicorn", "service:app", "--host", "0.0.0.0", "--port", "8080"]
