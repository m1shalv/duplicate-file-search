FROM python:3.12-slim
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends time && rm -rf /var/lib/apt/lists/*
COPY src/ ./src/
COPY tests/ ./tests/
RUN useradd -m appuser
USER appuser
CMD ["python", "src/main.py", "tests"]