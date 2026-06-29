from iam.domain.models import Device
from iam.infrastructure.repository import DeviceRepository


def validate_device(device_id: str, api_key: str) -> Device | None:
    device = DeviceRepository.find_by_id(device_id)
    if device is None or device.api_key != api_key:
        return None
    return device
