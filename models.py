
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from database import Base
from sqlalchemy import Column, Integer, String, DateTime, Numeric


class Employee(Base):

    __tablename__ = "employees"

    employee_id = Column(
        Integer,
        primary_key=True
    )

    full_name = Column(
        String(100),
        nullable=False
    )

    email = Column(
        String(150),
        unique=True,
        nullable=False
    )

    department = Column(
        String(100)
    )

    employment_status = Column(
        String(20),
        default="Active"
    )

    created_at = Column(
        DateTime,
        server_default=func.current_timestamp()
    )

class LeaveBalance(Base):

    __tablename__ = "leave_balances"

    balance_id = Column(
        Integer,
        primary_key=True
    )

    employee_id = Column(
        Integer,
        nullable=False
    )

    leave_type = Column(
        String(30),
        nullable=False
    )

    allocated_days = Column(
        Numeric(5, 1),
        nullable=False
    )

    used_days = Column(
        Numeric(5, 1),
        default=0
    )

    created_at = Column(
        DateTime,
        server_default=func.current_timestamp()
    )

from sqlalchemy import Column, Integer, String, DateTime, Numeric, Date, Text

class LeaveRequest(Base):

    __tablename__ = "leave_requests"

    request_id = Column(
        Integer,
        primary_key=True
    )

    employee_id = Column(
        Integer,
        nullable=False
    )

    leave_type = Column(
        String(30),
        nullable=False
    )

    from_date = Column(
        Date,
        nullable=False
    )

    to_date = Column(
        Date,
        nullable=False
    )

    reason = Column(
        Text
    )

    status = Column(
        String(20),
        default="Pending"
    )

    applied_at = Column(
        DateTime,
        server_default=func.current_timestamp()
    )

