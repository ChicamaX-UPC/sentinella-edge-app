import json
from monitoring.domain.models import SensorReading
from monitoring.infrastructure.repository import SensorReadingRepository
from shared.infrastructure.config import INCLINATION_CRITICAL_THRESHOLD, PLUVIOMETER_CRITICAL_THRESHOLD


def register_reading(payload: dict, device) -> None:
    tilt_deg = float(payload["tilt_deg"])
    rain_pct = float(payload["rain_pct"])
    rain_adc = int(payload["rain_adc"])
    raw = json.dumps(payload)

    tilt_status = "CRITICAL" if tilt_deg > INCLINATION_CRITICAL_THRESHOLD else "OK"
    rain_status = "CRITICAL" if rain_pct > PLUVIOMETER_CRITICAL_THRESHOLD else "OK"

    inclination = SensorReading(
        device_id=device.device_id,
        node_id=device.node_id,
        sensor_type="INCLINATION",
        value=tilt_deg,
        unit="deg",
        status=tilt_status,
        raw_payload=raw,
    )
    pluviometer = SensorReading(
        device_id=device.device_id,
        node_id=device.node_id,
        sensor_type="PLUVIOMETER",
        value=rain_pct,
        unit="%",
        status=rain_status,
        raw_payload=raw,
    )

    SensorReadingRepository.save(inclination)
    SensorReadingRepository.save(pluviometer)
