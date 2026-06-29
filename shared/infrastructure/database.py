from peewee import SqliteDatabase, DatabaseProxy

db = DatabaseProxy()


def init_db():
    from shared.infrastructure.config import EDGE_DB_PATH
    from iam.domain.models import Device
    from monitoring.domain.models import SensorReading

    sqlite = SqliteDatabase(EDGE_DB_PATH, pragmas={"journal_mode": "wal"})
    db.initialize(sqlite)
    db.connect()
    db.create_tables([Device, SensorReading], safe=True)
