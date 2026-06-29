import json
import threading
import time
import requests
from monitoring.infrastructure.repository import SensorReadingRepository
from shared.infrastructure.config import (
    GATEWAY_URL,
    EDGE_API_KEY,
    READINGS_FLUSH_SECONDS,
    READINGS_FLUSH_BATCH_SIZE,
)

READINGS_ENDPOINT = "api/v1/monitoring/readings/ingest"


def _flush():
    readings = SensorReadingRepository.get_unflushed(READINGS_FLUSH_BATCH_SIZE)
    if not readings:
        return

    flushed_ids = []
    for r in readings:
        payload = {
            "nodeId": str(r.node_id),
            "timestamp": r.timestamp.isoformat(),
            "sensorType": r.sensor_type,
            "value": r.value,
            "unit": r.unit,
            "status": r.status,
            "rawPayload": r.raw_payload,
        }
        try:
            response = requests.post(
                f"{GATEWAY_URL}/{READINGS_ENDPOINT}",
                json=payload,
                headers={"X-API-Key": EDGE_API_KEY, "Content-Type": "application/json"},
                timeout=10,
            )
            if response.status_code in (200, 201, 202):
                flushed_ids.append(r.id)
            else:
                print(f"[FLUSHER] Backend rejected reading — {response.status_code}: {response.text}")
        except requests.RequestException as e:
            print(f"[FLUSHER] Gateway unreachable — will retry: {e}")

    if flushed_ids:
        SensorReadingRepository.mark_flushed(flushed_ids)
        print(f"[FLUSHER] {len(flushed_ids)} reading(s) forwarded via gateway")


def _loop():
    while True:
        time.sleep(READINGS_FLUSH_SECONDS)
        _flush()


def start_flusher():
    t = threading.Thread(target=_loop, daemon=True, name="readings-flusher")
    t.start()
    print(f"[FLUSHER] Started — flushing every {READINGS_FLUSH_SECONDS}s via {GATEWAY_URL}")
