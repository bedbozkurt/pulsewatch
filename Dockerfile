FROM python:3.14-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/  ./app/
COPY sites.txt .
RUN useradd --system pulsewatch
USER pulsewatch
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
