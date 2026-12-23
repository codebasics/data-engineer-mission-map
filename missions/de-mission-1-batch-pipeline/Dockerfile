FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python", "src/pipeline.py", "--from", "2026-11-01", "--to", "2026-11-30"]
