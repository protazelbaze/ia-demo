FROM python:3.10-slim

WORKDIR /app

# Installer dépendances
RUN pip install --no-cache-dir fastapi uvicorn transformers torch pydantic

COPY app.py .

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
