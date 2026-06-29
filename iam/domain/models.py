from peewee import Model, CharField
from shared.infrastructure.database import db


class Device(Model):
    device_id = CharField(primary_key=True)
    api_key = CharField()
    node_id = CharField()

    class Meta:
        database = db
        table_name = "devices"
