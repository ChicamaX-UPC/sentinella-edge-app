import json
import threading
import time
import pika
from monitoring.infrastructure.repository import SensorReadingRepository
from shared.infrastructure.config import (
    RABBITMQ_URL,
    READINGS_FLUSH_SECONDS,
    READINGS_FLUSH_BATCH_SIZE,
)

EXCHANGE = "sentinella"
ROUTING_KEY = "telemetry"


def _flush():
    readings = SensorReadingRepository.get_unflushed(READINGS_FLUSH_BATCH_SIZE)
    if not readings:
        return

    try:
        conn = pika.BlockingConnection(pika.URLParameters(RABBITMQ_URL))
        channel = conn.channel()
        channel.exchange_declare(exchange=EXCHANGE, exchange_type="direct", durable=True)

        for r in readings:
            message = {
                "nodeId": str(r.node_id),
                "timestamp": r.timestamp.isoformat(),
                "sensorType": r.sensor_type,
                "value": r.value,
                "unit": r.unit,
                "status": r.status,
                "rawPayload": r.raw_payload,
            }
            channel.basic_publish(
                exchange=EXCHANGE,
                routing_key=ROUTING_KEY,
                body=json.dumps(message),
                properties=pika.BasicProperties(
                    content_type="application/json",
                    delivery_mode=2,  # persistent
                ),
            )

        conn.close()
        SensorReadingRepository.mark_flushed([r.id for r in readings])
        print(f"[FLUSHER] {len(readings)} reading(s) sent to RabbitMQ")

    except Exception as e:
        print(f"[FLUSHER] RabbitMQ unavailable — will retry: {e}")


def _loop():
    while True:
        time.sleep(READINGS_FLUSH_SECONDS)
        _flush()


def start_flusher():
    t = threading.Thread(target=_loop, daemon=True, name="readings-flusher")
    t.start()
    print(f"[FLUSHER] Started — flushing every {READINGS_FLUSH_SECONDS}s")
