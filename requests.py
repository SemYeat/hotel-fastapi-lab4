"""Функции выборки для основных процессов гостиницы."""
from datetime import date
from sqlalchemy import exists
from sqlmodel import Session, select
from models import Booking, Guest, Payment, ProvidedService, Room, RoomCategory, Service, Stay


def available_rooms(session: Session, arrival: date, departure: date):
    """Свободные готовые номера на интервал [заезд, выезд)."""
    if arrival >= departure:
        raise ValueError("Дата выезда должна быть позже даты заезда")
    occupied = exists(select(Booking.id).where(
        Booking.room_id == Room.id,
        Booking.status.in_(["confirmed", "checked_in"]),
        Booking.check_in_date < departure,
        Booking.check_out_date > arrival,
    ))
    return session.exec(select(Room, RoomCategory).join(RoomCategory).where(
        Room.status == "ready", ~occupied
    ).order_by(Room.room_number)).all()


def guest_bookings(session: Session, guest_id: int):
    return session.exec(select(Booking, Room).join(Room).where(
        Booking.guest_id == guest_id
    ).order_by(Booking.check_in_date)).all()


def current_stays(session: Session):
    return session.exec(select(Stay, Guest, Room).join(Booking, Stay.booking_id == Booking.id)
        .join(Guest, Booking.guest_id == Guest.id).join(Room, Booking.room_id == Room.id)
        .where(Stay.actual_check_out == None).order_by(Room.room_number)).all()  # noqa: E711


def services_for_stay(session: Session, stay_id: int):
    return session.exec(select(ProvidedService, Service).join(Service).where(
        ProvidedService.stay_id == stay_id).order_by(ProvidedService.provided_at)).all()


def payments_for_booking(session: Session, booking_id: int):
    return session.exec(select(Payment).where(Payment.booking_id == booking_id)
        .order_by(Payment.paid_at)).all()
