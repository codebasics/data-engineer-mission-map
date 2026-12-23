import os
DOMAIN = os.getenv("DOMAIN", "retail")
DATA_DIR = os.getenv("DATA_DIR", f"data/{DOMAIN}")
API_URL = os.getenv("API_URL", "http://localhost:8000")
DB_URL = os.getenv("DB_URL", "postgresql+psycopg2://de:de@localhost:5432/warehouse")
