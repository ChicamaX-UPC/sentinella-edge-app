import os
from dotenv import load_dotenv

load_dotenv()

GATEWAY_URL = os.getenv("GATEWAY_URL", "http://localhost:5001")
NODE_ID = os.getenv("NODE_ID", "")

PORT = int(os.getenv("PORT", 5000))
EDGE_API_KEY = os.getenv("EDGE_API_KEY", "replace-with-secure-key")
EDGE_DB_PATH = os.getenv("EDGE_DB_PATH", "sentinella_edge.db")
EDGE_DEBUG = os.getenv("EDGE_DEBUG", "true").lower() == "true"

READINGS_FLUSH_SECONDS = int(os.getenv("READINGS_FLUSH_SECONDS", 5))
READINGS_FLUSH_BATCH_SIZE = int(os.getenv("READINGS_FLUSH_BATCH_SIZE", 50))

# tilt_deg llega como desviacion (deformacion) respecto a la linea base calibrada
# en el firmware, no como angulo absoluto -- por eso el umbral es bajo (grados).
INCLINATION_CRITICAL_THRESHOLD = float(os.getenv("INCLINATION_CRITICAL_THRESHOLD", 5.0))
PLUVIOMETER_CRITICAL_THRESHOLD = float(os.getenv("PLUVIOMETER_CRITICAL_THRESHOLD", 50.0))
