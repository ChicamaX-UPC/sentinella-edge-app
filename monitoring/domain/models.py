from datetime import datetime, timezone
from uuid import uuid4
from peewee import Model, UUIDField, CharField, FloatField, BooleanField, DateTimeField, TextField
from shared.infrastructure.database import db


class SensorReading(Model):
    id = UUIDField(primary_key=True, default=uuid4)
    device_id = CharField()
    node_id = CharField()
    sensor_type = CharField()   # "INCLINATION" | "PLUVIOMETER"
    value = FloatField()
    unit = CharField()
    status = CharField()        # "OK" | "CRITICAL"
    raw_payload = TextField()
    timestamp = DateTimeField(default=lambda: datetime.now(timezone.utc))
    flushed = BooleanField(default=False)

    class Meta:
        database = db
        table_name = "sensor_readings"
