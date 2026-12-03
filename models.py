"""Таблицы гостиницы из схемы лабораторной работы № 2."""
from datetime import date
from decimal import Decimal
from typing import Optional

from pydantic import NaiveDatetime
from sqlalchemy import CheckConstraint
from sqlmodel import Field, SQLModel


class Guest(SQLModel, table=True):
    __tablename__ = "guest"
    id: Optional[int] = Field(default=None, primary_key=True)
    last_name: str
    first_name: str
    middle_name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None


class Employee(SQLModel, table=True):
    __tablename__ = "employee"
    id: Optional[int] = Field(default=None, primary_key=True)
    last_name: str
    first_name: str
    middle_name: Optional[str] = None
    position: str
    phone: Optional[str] = None


class RoomCategory(SQLModel, table=True):
    __tablename__ = "room_category"
    __table_args__ = (CheckConstraint("capacity > 0"), CheckConstraint("base_price >= 0"))
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    capacity: int
    base_price: Decimal = Field(max_digits=10, decimal_places=2)
    description: Optional[str] = None


class Room(SQLModel, table=True):
    __tablename__ = "room"
    id: Optional[int] = Field(default=None, primary_key=True)
    room_number: str = Field(unique=True)
    floor: int
    category_id: int = Field(foreign_key="room_category.id")
    status: str


class Booking(SQLModel, table=True):
    __tablename__ = "booking"
    __table_args__ = (CheckConstraint("check_out_date > check_in_date"),)
    id: Optional[int] = Field(default=None, primary_key=True)
    guest_id: int = Field(foreign_key="guest.id")
    room_id: int = Field(foreign_key="room.id")
    employee_id: Optional[int] = Field(default=None, foreign_key="employee.id")
    booked_at: NaiveDatetime
    check_in_date: date
    check_out_date: date
    status: str


class Stay(SQLModel, table=True):
    __tablename__ = "stay"
    __table_args__ = (CheckConstraint("actual_check_out IS NULL OR actual_check_out >= actual_check_in"),)
    id: Optional[int] = Field(default=None, primary_key=True)
    booking_id: int = Field(foreign_key="booking.id", unique=True)
    actual_check_in: NaiveDatetime
    actual_check_out: Optional[NaiveDatetime] = None


class Service(SQLModel, table=True):
    __tablename__ = "service"
    __table_args__ = (CheckConstraint("price >= 0"),)
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    description: Optional[str] = None
    price: Decimal = Field(max_digits=10, decimal_places=2)


class ProvidedService(SQLModel, table=True):
    __tablename__ = "provided_service"
    __table_args__ = (CheckConstraint("quantity > 0"), CheckConstraint("unit_price >= 0"))
    id: Optional[int] = Field(default=None, primary_key=True)
    stay_id: int = Field(foreign_key="stay.id")
    service_id: int = Field(foreign_key="service.id")
    provided_at: NaiveDatetime
    quantity: int
    unit_price: Decimal = Field(max_digits=10, decimal_places=2)


class Payment(SQLModel, table=True):
    __tablename__ = "payment"
    __table_args__ = (CheckConstraint("amount > 0"),)
    id: Optional[int] = Field(default=None, primary_key=True)
    booking_id: int = Field(foreign_key="booking.id")
    paid_at: NaiveDatetime
    amount: Decimal = Field(max_digits=10, decimal_places=2)
    method: str
