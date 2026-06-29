from iam.domain.models import Device


class DeviceRepository:
    @staticmethod
    def find_by_id(device_id: str) -> Device | None:
        return Device.get_or_none(Device.device_id == device_id)

    @staticmethod
    def upsert(device_id: str, api_key: str, node_id: str) -> None:
        Device.insert(device_id=device_id, api_key=api_key, node_id=node_id).on_conflict(
            conflict_target=[Device.device_id],
            update={Device.api_key: api_key, Device.node_id: node_id},
        ).execute()
