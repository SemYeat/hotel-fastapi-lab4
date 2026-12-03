"""Подключение SQLite и создание таблиц."""
from pathlib import Path
from sqlalchemy import event
from sqlmodel import SQLModel, create_engine
import models  # noqa: F401 - регистрация таблиц

DB_PATH = Path(__file__).resolve().parent / "hotel.db"
engine = create_engine(f"sqlite:///{DB_PATH.as_posix()}", connect_args={"check_same_thread": False})


@event.listens_for(engine, "connect")
def enable_foreign_keys(connection, _record):
    cursor = connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


def create_db():
    SQLModel.metadata.create_all(engine)
