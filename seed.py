"""Создание тестовой БД. Существующие данные не удаляются."""
from datetime import date, datetime
from decimal import Decimal
from sqlmodel import Session, select
from database import create_db, engine
from models import Booking, Employee, Guest, Payment, ProvidedService, Room, RoomCategory, Service, Stay


def seed():
    create_db()
    with Session(engine) as session:
        if session.exec(select(Guest.id)).first() is not None:
            print("База уже содержит гостей. Данные не изменены.")
            return
        session.add_all([
            Guest(id=1, first_name="Анна", last_name="Иванова", phone="+70000000001"),
            Guest(id=2, first_name="Иван", last_name="Петров", email="ivan@example.test"),
            Employee(id=1, first_name="Мария", last_name="Соколова", position="Администратор"),
            RoomCategory(id=1, name="Стандарт", capacity=2, base_price=Decimal("3500.00")),
            RoomCategory(id=2, name="Люкс", capacity=2, base_price=Decimal("6000.00")),
        ])
        session.flush()
        session.add_all([
            Room(id=1, room_number="101", floor=1, category_id=1, status="ready"),
            Room(id=2, room_number="201", floor=2, category_id=2, status="ready"),
            Room(id=3, room_number="102", floor=1, category_id=1, status="maintenance"),
            Service(id=1, name="Завтрак", price=Decimal("500.00")),
            Service(id=2, name="Стирка", price=Decimal("300.00")),
        ])
        session.flush()
        session.add_all([
            Booking(id=1, guest_id=1, room_id=1, employee_id=1, booked_at=datetime(2026, 12, 1, 10), check_in_date=date(2026, 12, 10), check_out_date=date(2026, 12, 13), status="checked_in"),
            Booking(id=2, guest_id=2, room_id=2, booked_at=datetime(2026, 12, 2, 11), check_in_date=date(2026, 12, 11), check_out_date=date(2026, 12, 14), status="cancelled"),
        ])
        session.flush()
        session.add_all([
            Stay(id=1, booking_id=1, actual_check_in=datetime(2026, 12, 10, 14)),
            Payment(id=1, booking_id=1, paid_at=datetime(2026, 12, 1, 10, 10), amount=Decimal("3500.00"), method="card"),
            Payment(id=2, booking_id=1, paid_at=datetime(2026, 12, 10, 14, 30), amount=Decimal("7000.00"), method="cash"),
        ])
        session.flush()
        session.add(ProvidedService(id=1, stay_id=1, service_id=1, provided_at=datetime(2026, 12, 11, 9), quantity=2, unit_price=Decimal("500.00")))
        session.commit()
    print("База создана и заполнена тестовыми данными.")


if __name__ == "__main__":
    seed()
