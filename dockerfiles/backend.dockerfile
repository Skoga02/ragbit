FROM python:3.13-slim

# puts in app folder in the root and changes my directory to /app
WORKDIR /app/

# /app/backend, but I am still in /app
COPY backend backend

# Instead of installing a package -> keeps structure as is
ENV PYTHONPATH=/app/backend

# Install uv
RUN pip install --no-cache-dir uv

WORKDIR /app/backend/src/backend

# Install packages
RUN uv sync --no-dev

# Runs the api
CMD ["uv", "run", "uvicorn", "api:app",  "--host", "0.0.0.0", "--port", "8000"]