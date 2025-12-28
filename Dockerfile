FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ src/

RUN useradd -m celeryuser
USER celeryuser

CMD ["celery", "-A", "src.celery_app", "worker", "--loglevel=info"]
