import os
from flask import Flask
from shared.infrastructure.database import init_db
from shared.infrastructure.config import EDGE_API_KEY, NODE_ID, PORT, EDGE_DEBUG
from iam.infrastructure.repository import DeviceRepository
from monitoring.infrastructure.flusher import start_flusher
from monitoring.interfaces.blueprint import monitoring_bp

app = Flask(__name__)
app.register_blueprint(monitoring_bp)


def seed_device():
    DeviceRepository.upsert(
        device_id="sentinella-001",
        api_key=EDGE_API_KEY,
        node_id=NODE_ID,
    )
    print(f"[IAM]     Device 'sentinella-001' seeded — node_id={NODE_ID or '(not set)'}")


def bootstrap():
    init_db()
    seed_device()
    start_flusher()
    print("[EDGE]    Sentinella Edge Application ready\n")


bootstrap()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT, debug=EDGE_DEBUG)
