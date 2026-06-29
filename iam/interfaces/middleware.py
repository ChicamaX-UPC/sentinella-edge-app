from functools import wraps
from flask import request, g, jsonify
from iam.application.authenticate import validate_device


def require_api_key(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        api_key = request.headers.get("X-API-Key")
        body = request.get_json(silent=True) or {}
        device_id = body.get("device_id")

        if not api_key or not device_id:
            return jsonify({"error": "Missing X-API-Key header or device_id"}), 401

        device = validate_device(device_id, api_key)
        if device is None:
            return jsonify({"error": "Invalid credentials"}), 401

        g.device = device
        return f(*args, **kwargs)

    return decorated
