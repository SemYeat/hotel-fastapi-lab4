"""API гостиницы для лабораторной работы 4."""
from datetime import date
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query
from sqlmodel import Session

from database import engine
from models import Booking, Guest, Stay
from requests import available_rooms, current_stays, guest_bookings, payments_for_booking, services_for_stay

app = FastAPI(title="Гостиница - API", version="1.0.0")


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]


@app.get("/rooms/available", summary="Свободные номера")
def read_available_rooms(session: SessionDep, arrival: Annotated[date, Query(description="Дата заезда")], departure: Annotated[date, Query(description="Дата выезда")]):
    if arrival >= departure:
        raise HTTPException(status_code=400, detail="Дата выезда должна быть позже даты заезда")
    return [{"room": room, "category": category} for room, category in available_rooms(session, arrival, departure)]


@app.get("/guests/{guest_id}/bookings", summary="Бронирования гостя")
def read_guest_bookings(guest_id: int, session: SessionDep):
    if not session.get(Guest, guest_id):
        raise HTTPException(status_code=404, detail="Гость не найден")
    return [{"booking": booking, "room": room} for booking, room in guest_bookings(session, guest_id)]


@app.get("/stays/current", summary="Текущие проживания")
def read_current_stays(session: SessionDep):
    return [{"stay": stay, "guest": guest, "room": room} for stay, guest, room in current_stays(session)]


@app.get("/stays/{stay_id}/services", summary="Услуги проживания")
def read_services(stay_id: int, session: SessionDep):
    if not session.get(Stay, stay_id):
        raise HTTPException(status_code=404, detail="Проживание не найдено")
    return [{"provided_service": item, "service": service} for item, service in services_for_stay(session, stay_id)]


@app.get("/bookings/{booking_id}/payments", summary="Платежи бронирования")
def read_payments(booking_id: int, session: SessionDep):
    if not session.get(Booking, booking_id):
        raise HTTPException(status_code=404, detail="Бронирование не найдено")
    return payments_for_booking(session, booking_id)
