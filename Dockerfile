FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8000

WORKDIR /app

RUN useradd --create-home --uid 10001 app

COPY pyproject.toml ./
COPY payment ./payment
RUN pip install --no-cache-dir .

USER 10001:10001

EXPOSE 8000

CMD ["sh", "-c", "uvicorn payment.main:app --host 0.0.0.0 --port ${PORT}"]
