# Use the official Python image
FROM docker.io/python:3.13-slim

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Install the project into /app
COPY . /app
WORKDIR /app

# Install dependencies
RUN uv sync

EXPOSE 8010

# Run the FastMCP server
CMD ["uv", "run", "main.py"]
