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




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    default_currency = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Trips(Base):
    __tablename__ = 'trips'
    id = Column(Integer, primary_key=True, autoincrement=True )
    creator_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    start_date_dt = Column(DateTime, primary_key=False )
    end_date_dt = Column(DateTime, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class ItineraryItems(Base):
    __tablename__ = 'itinerary_items'
    id = Column(Integer, primary_key=True, autoincrement=True )
    trip_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    location_name = Column(String, primary_key=False )
    start_time_dt = Column(DateTime, primary_key=False )
    order_index = Column(Integer, primary_key=False )


class Expenses(Base):
    __tablename__ = 'expenses'
    id = Column(Integer, primary_key=True, autoincrement=True )
    trip_id = Column(Integer, primary_key=False )
    logged_by_user_id = Column(Integer, primary_key=False )
    amount = Column(Float, primary_key=False )
    currency = Column(String, primary_key=False )
    category = Column(String, primary_key=False )


class TripCollaborators(Base):
    __tablename__ = 'trip_collaborators'
    user_id = Column(Integer, primary_key=True )
    trip_id = Column(Integer, primary_key=True )
    permission_level = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


