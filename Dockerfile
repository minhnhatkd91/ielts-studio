FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PUBLIC_MODE=1 \
    GEMINI_MODEL=gemini-3.5-flash-lite \
    AI_DAILY_LIMIT=15 \
    PORT=7860

# Hugging Face Spaces runs containers as non-root UID 1000
RUN useradd -m -u 1000 appuser

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

COPY --chown=appuser:appuser app ./app
COPY --chown=appuser:appuser static ./static

RUN mkdir -p /app/data/audio && chown -R appuser:appuser /app/data

USER appuser

EXPOSE 7860

CMD ["sh", "-c", "python -m uvicorn app.server:app --host 0.0.0.0 --port ${PORT:-7860} --proxy-headers --forwarded-allow-ips='*'"]
