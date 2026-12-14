FROM python:3.12-slim
WORKDIR /app
COPY src/ ./src/
COPY tests/ ./tests/
RUN useradd -m appuser
USER appuser
CMD ["python", "src/main.py", "tests"]