from monitoring.domain.models import SensorReading


class SensorReadingRepository:
    @staticmethod
    def save(reading: SensorReading) -> None:
        reading.save(force_insert=True)

    @staticmethod
    def get_unflushed(limit: int) -> list[SensorReading]:
        return list(
            SensorReading.select()
            .where(SensorReading.flushed == False)
            .order_by(SensorReading.timestamp)
            .limit(limit)
        )

    @staticmethod
    def mark_flushed(ids: list) -> None:
        SensorReading.update(flushed=True).where(SensorReading.id.in_(ids)).execute()
