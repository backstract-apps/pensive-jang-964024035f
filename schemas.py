from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    default_currency: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    default_currency: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Trips(BaseModel):
    creator_id: Optional[int]=None
    title: Optional[str]=None
    start_date_dt: Optional[Any]=None
    end_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadTrips(BaseModel):
    creator_id: Optional[int]=None
    title: Optional[str]=None
    start_date_dt: Optional[Any]=None
    end_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ItineraryItems(BaseModel):
    trip_id: Optional[int]=None
    title: Optional[str]=None
    location_name: Optional[str]=None
    start_time_dt: Optional[Any]=None
    order_index: Optional[int]=None


class ReadItineraryItems(BaseModel):
    trip_id: Optional[int]=None
    title: Optional[str]=None
    location_name: Optional[str]=None
    start_time_dt: Optional[Any]=None
    order_index: Optional[int]=None
    class Config:
        from_attributes = True


class Expenses(BaseModel):
    trip_id: Optional[int]=None
    logged_by_user_id: Optional[int]=None
    amount: Optional[float]=None
    currency: Optional[str]=None
    category: Optional[str]=None


class ReadExpenses(BaseModel):
    trip_id: Optional[int]=None
    logged_by_user_id: Optional[int]=None
    amount: Optional[float]=None
    currency: Optional[str]=None
    category: Optional[str]=None
    class Config:
        from_attributes = True


class TripCollaborators(BaseModel):
    user_id: int
    trip_id: int
    permission_level: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTripCollaborators(BaseModel):
    user_id: int
    trip_id: int
    permission_level: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostItineraryItems(BaseModel):
    trip_id: Optional[int]=None
    title: Optional[str]=None
    location_name: Optional[str]=None
    start_time_dt: Optional[str]=None
    order_index: Optional[int]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    default_currency: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostExpenses(BaseModel):
    trip_id: Optional[int]=None
    logged_by_user_id: Optional[int]=None
    amount: Optional[Any]=None
    currency: Optional[str]=None
    category: Optional[str]=None

    class Config:
        from_attributes = True



class PutExpensesId(BaseModel):
    id: int = Field(...)
    trip_id: Optional[int]=None
    logged_by_user_id: Optional[int]=None
    amount: Optional[Any]=None
    currency: Optional[str]=None
    category: Optional[str]=None

    class Config:
        from_attributes = True



class PostTrips(BaseModel):
    creator_id: Optional[int]=None
    title: Optional[str]=None
    start_date_dt: Optional[str]=None
    end_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTripsId(BaseModel):
    id: int = Field(...)
    creator_id: Optional[int]=None
    title: Optional[str]=None
    start_date_dt: Optional[str]=None
    end_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutItineraryItemsId(BaseModel):
    id: int = Field(...)
    trip_id: Optional[int]=None
    title: Optional[str]=None
    location_name: Optional[str]=None
    start_time_dt: Optional[str]=None
    order_index: Optional[int]=None

    class Config:
        from_attributes = True



class PostTripCollaborators(BaseModel):
    user_id: int = Field(...)
    trip_id: int = Field(...)
    permission_level: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTripCollaboratorsUserId(BaseModel):
    user_id: int = Field(...)
    trip_id: int = Field(...)
    permission_level: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    default_currency: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetItineraryItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_itinerary_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteExpensesIdQueryParams(BaseModel):
    """Query parameter validation for delete_expenses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTripsIdQueryParams(BaseModel):
    """Query parameter validation for delete_trips_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTripCollaboratorsUserIdQueryParams(BaseModel):
    """Query parameter validation for get_trip_collaborators_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteTripCollaboratorsUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_trip_collaborators_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetExpensesIdQueryParams(BaseModel):
    """Query parameter validation for get_expenses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTripsIdQueryParams(BaseModel):
    """Query parameter validation for get_trips_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteItineraryItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_itinerary_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
