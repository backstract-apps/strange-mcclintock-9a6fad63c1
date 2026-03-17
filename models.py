from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Categories(Base):
    __tablename__ = "categories"

    category_id = Column(Integer, primary_key=True, autoincrement=True)
    category_name = Column(String, autoincrement=True)


class Expenses(Base):
    __tablename__ = "expenses"

    expense_id = Column(Integer, primary_key=True, autoincrement=True)
    group_id = Column(Integer)
    user_id = Column(Integer)
    category_id = Column(Integer)
    amount = Column(String, autoincrement=True)
    expense_date = Column(Date, autoincrement=True)
    note = Column(String, nullable=True, autoincrement=True)
    created_at = Column(DateTime, nullable=True, autoincrement=True, server_default=text("now()"))


class UserGroups(Base):
    __tablename__ = "user_groups"

    group_id = Column(Integer, primary_key=True, autoincrement=True)
    group_name = Column(String, autoincrement=True)
    created_by = Column(Integer, nullable=True)
    created_at = Column(DateTime, nullable=True, autoincrement=True, server_default=text("now()"))


class Users(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, autoincrement=True)
    email = Column(String, nullable=True, autoincrement=True)
    password = Column(String, autoincrement=True)
    created_at = Column(DateTime, nullable=True, autoincrement=True, server_default=text("now()"))


class GroupMembers(Base):
    __tablename__ = "group_members"

    member_id = Column(Integer, primary_key=True, autoincrement=True)
    group_id = Column(Integer)
    user_id = Column(Integer)
    role = Column(String, nullable=True, autoincrement=True)


class Notes(Base):
    __tablename__ = "notes"

    note_id = Column(Integer, primary_key=True, autoincrement=True)
    group_id = Column(Integer)
    user_id = Column(Integer)
    note_text = Column(Text, autoincrement=True)
    created_at = Column(DateTime, nullable=True, autoincrement=True, server_default=text("now()"))


class Reminders(Base):
    __tablename__ = "reminders"

    reminder_id = Column(Integer, primary_key=True, autoincrement=True)
    group_id = Column(Integer)
    title = Column(String, nullable=True, autoincrement=True)
    due_date = Column(Date, autoincrement=True)
    amount = Column(String, nullable=True, autoincrement=True)
    status = Column(String, nullable=True, autoincrement=True)


