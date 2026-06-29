from flask import Blueprint, request, jsonify, g
from iam.interfaces.middleware import require_api_key
from monitoring.application.register import register_reading

monitoring_bp = Blueprint("monitoring", __name__, url_prefix="/api/v1/monitoring")

REQUIRED_FIELDS = {"device_id", "tilt_deg", "rain_adc", "rain_pct", "status"}


@monitoring_bp.post("/readings")
@require_api_key
def receive_reading():
    body = request.get_json(silent=True) or {}
    missing = REQUIRED_FIELDS - body.keys()
    if missing:
        return jsonify({"error": f"Missing fields: {sorted(missing)}"}), 400

    register_reading(body, g.device)
    return jsonify({"message": "Reading accepted"}), 202
