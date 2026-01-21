from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_itinerary_items_id(db: Session, id: int):

    query = db.query(models.ItineraryItems)
    query = query.filter(and_(models.ItineraryItems.id == id))

    itinerary_items_one = query.first()

    itinerary_items_one = (
        (
            itinerary_items_one.to_dict()
            if hasattr(itinerary_items_one, "to_dict")
            else vars(itinerary_items_one)
        )
        if itinerary_items_one
        else itinerary_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_one": itinerary_items_one},
    }
    return res


async def post_itinerary_items(db: Session, raw_data: schemas.PostItineraryItems):
    trip_id: int = raw_data.trip_id
    title: str = raw_data.title
    location_name: str = raw_data.location_name
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    order_index: int = raw_data.order_index

    record_to_be_added = {
        "title": title,
        "trip_id": trip_id,
        "order_index": order_index,
        "location_name": location_name,
        "start_time_dt": start_time_dt,
    }
    new_itinerary_items = models.ItineraryItems(**record_to_be_added)
    db.add(new_itinerary_items)
    db.commit()
    # db.refresh(new_itinerary_items)
    itinerary_items_inserted_record = new_itinerary_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_inserted_record": itinerary_items_inserted_record},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    default_currency: str = raw_data.default_currency
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
        "default_currency": default_currency,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def post_expenses(db: Session, raw_data: schemas.PostExpenses):
    trip_id: int = raw_data.trip_id
    logged_by_user_id: int = raw_data.logged_by_user_id
    amount: float = raw_data.amount
    currency: str = raw_data.currency
    category: str = raw_data.category

    record_to_be_added = {
        "amount": amount,
        "trip_id": trip_id,
        "category": category,
        "currency": currency,
        "logged_by_user_id": logged_by_user_id,
    }
    new_expenses = models.Expenses(**record_to_be_added)
    db.add(new_expenses)
    db.commit()
    # db.refresh(new_expenses)
    expenses_inserted_record = new_expenses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_inserted_record": expenses_inserted_record},
    }
    return res


async def put_expenses_id(db: Session, raw_data: schemas.PutExpensesId):
    id: int = raw_data.id
    trip_id: int = raw_data.trip_id
    logged_by_user_id: int = raw_data.logged_by_user_id
    amount: float = raw_data.amount
    currency: str = raw_data.currency
    category: str = raw_data.category

    query = db.query(models.Expenses)
    query = query.filter(and_(models.Expenses.id == id))
    expenses_edited_record = query.first()

    if expenses_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "trip_id": trip_id,
            "category": category,
            "currency": currency,
            "logged_by_user_id": logged_by_user_id,
        }.items():
            setattr(expenses_edited_record, key, value)

        db.commit()

        # db.refresh(expenses_edited_record)

        expenses_edited_record = (
            expenses_edited_record.to_dict()
            if hasattr(expenses_edited_record, "to_dict")
            else vars(expenses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_edited_record": expenses_edited_record},
    }
    return res


async def delete_expenses_id(db: Session, id: int):

    query = db.query(models.Expenses)
    query = query.filter(and_(models.Expenses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        expenses_deleted = record_to_delete.to_dict()
    else:
        expenses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_deleted": expenses_deleted},
    }
    return res


async def get_trip_collaborators(db: Session):

    query = db.query(models.TripCollaborators)

    trip_collaborators_all = query.all()
    trip_collaborators_all = (
        [new_data.to_dict() for new_data in trip_collaborators_all]
        if trip_collaborators_all
        else trip_collaborators_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trip_collaborators_all": trip_collaborators_all},
    }
    return res


async def post_trips(db: Session, raw_data: schemas.PostTrips):
    creator_id: int = raw_data.creator_id
    title: str = raw_data.title
    start_date_dt: str = convert_to_datetime(raw_data.start_date_dt)
    end_date_dt: str = convert_to_datetime(raw_data.end_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "creator_id": creator_id,
        "end_date_dt": end_date_dt,
        "created_at_dt": created_at_dt,
        "start_date_dt": start_date_dt,
    }
    new_trips = models.Trips(**record_to_be_added)
    db.add(new_trips)
    db.commit()
    # db.refresh(new_trips)
    trips_inserted_record = new_trips.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_inserted_record": trips_inserted_record},
    }
    return res


async def put_trips_id(db: Session, raw_data: schemas.PutTripsId):
    id: int = raw_data.id
    creator_id: int = raw_data.creator_id
    title: str = raw_data.title
    start_date_dt: str = convert_to_datetime(raw_data.start_date_dt)
    end_date_dt: str = convert_to_datetime(raw_data.end_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))
    trips_edited_record = query.first()

    if trips_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "creator_id": creator_id,
            "end_date_dt": end_date_dt,
            "created_at_dt": created_at_dt,
            "start_date_dt": start_date_dt,
        }.items():
            setattr(trips_edited_record, key, value)

        db.commit()

        # db.refresh(trips_edited_record)

        trips_edited_record = (
            trips_edited_record.to_dict()
            if hasattr(trips_edited_record, "to_dict")
            else vars(trips_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_edited_record": trips_edited_record},
    }
    return res


async def delete_trips_id(db: Session, id: int):

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        trips_deleted = record_to_delete.to_dict()
    else:
        trips_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_deleted": trips_deleted},
    }
    return res


async def get_trip_collaborators_user_id(db: Session, user_id: int):

    query = db.query(models.TripCollaborators)
    query = query.filter(and_(models.TripCollaborators.user_id == user_id))

    trip_collaborators_one = query.first()

    trip_collaborators_one = (
        (
            trip_collaborators_one.to_dict()
            if hasattr(trip_collaborators_one, "to_dict")
            else vars(trip_collaborators_one)
        )
        if trip_collaborators_one
        else trip_collaborators_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trip_collaborators_one": trip_collaborators_one},
    }
    return res


async def put_itinerary_items_id(db: Session, raw_data: schemas.PutItineraryItemsId):
    id: int = raw_data.id
    trip_id: int = raw_data.trip_id
    title: str = raw_data.title
    location_name: str = raw_data.location_name
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    order_index: int = raw_data.order_index

    query = db.query(models.ItineraryItems)
    query = query.filter(and_(models.ItineraryItems.id == id))
    itinerary_items_edited_record = query.first()

    if itinerary_items_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "trip_id": trip_id,
            "order_index": order_index,
            "location_name": location_name,
            "start_time_dt": start_time_dt,
        }.items():
            setattr(itinerary_items_edited_record, key, value)

        db.commit()

        # db.refresh(itinerary_items_edited_record)

        itinerary_items_edited_record = (
            itinerary_items_edited_record.to_dict()
            if hasattr(itinerary_items_edited_record, "to_dict")
            else vars(itinerary_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_edited_record": itinerary_items_edited_record},
    }
    return res


async def get_trips(db: Session):

    query = db.query(models.Trips)

    trips_all = query.all()
    trips_all = (
        [new_data.to_dict() for new_data in trips_all] if trips_all else trips_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_all": trips_all},
    }
    return res


async def post_trip_collaborators(db: Session, raw_data: schemas.PostTripCollaborators):
    user_id: int = raw_data.user_id
    trip_id: int = raw_data.trip_id
    permission_level: str = raw_data.permission_level
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "trip_id": trip_id,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "permission_level": permission_level,
    }
    new_trip_collaborators = models.TripCollaborators(**record_to_be_added)
    db.add(new_trip_collaborators)
    db.commit()
    # db.refresh(new_trip_collaborators)
    trip_collaborators_inserted_record = new_trip_collaborators.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "trip_collaborators_inserted_record": trip_collaborators_inserted_record
        },
    }
    return res


async def put_trip_collaborators_user_id(
    db: Session, raw_data: schemas.PutTripCollaboratorsUserId
):
    user_id: int = raw_data.user_id
    trip_id: int = raw_data.trip_id
    permission_level: str = raw_data.permission_level
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.TripCollaborators)
    query = query.filter(and_(models.TripCollaborators.user_id == user_id))
    trip_collaborators_edited_record = query.first()

    if trip_collaborators_edited_record:
        for key, value in {
            "trip_id": trip_id,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "permission_level": permission_level,
        }.items():
            setattr(trip_collaborators_edited_record, key, value)

        db.commit()

        # db.refresh(trip_collaborators_edited_record)

        trip_collaborators_edited_record = (
            trip_collaborators_edited_record.to_dict()
            if hasattr(trip_collaborators_edited_record, "to_dict")
            else vars(trip_collaborators_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trip_collaborators_edited_record": trip_collaborators_edited_record},
    }
    return res


async def delete_trip_collaborators_user_id(db: Session, user_id: int):

    query = db.query(models.TripCollaborators)
    query = query.filter(and_(models.TripCollaborators.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        trip_collaborators_deleted = record_to_delete.to_dict()
    else:
        trip_collaborators_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trip_collaborators_deleted": trip_collaborators_deleted},
    }
    return res


async def get_expenses(db: Session):

    query = db.query(models.Expenses)

    expenses_all = query.all()
    expenses_all = (
        [new_data.to_dict() for new_data in expenses_all]
        if expenses_all
        else expenses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_all": expenses_all},
    }
    return res


async def get_itinerary_items(db: Session):

    query = db.query(models.ItineraryItems)

    itinerary_items_all = query.all()
    itinerary_items_all = (
        [new_data.to_dict() for new_data in itinerary_items_all]
        if itinerary_items_all
        else itinerary_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_all": itinerary_items_all},
    }
    return res


async def get_expenses_id(db: Session, id: int):

    query = db.query(models.Expenses)
    query = query.filter(and_(models.Expenses.id == id))

    expenses_one = query.first()

    expenses_one = (
        (
            expenses_one.to_dict()
            if hasattr(expenses_one, "to_dict")
            else vars(expenses_one)
        )
        if expenses_one
        else expenses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_one": expenses_one},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_trips_id(db: Session, id: int):

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))

    trips_one = query.first()

    trips_one = (
        (trips_one.to_dict() if hasattr(trips_one, "to_dict") else vars(trips_one))
        if trips_one
        else trips_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_one": trips_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    default_currency: str = raw_data.default_currency
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
            "default_currency": default_currency,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_itinerary_items_id(db: Session, id: int):

    query = db.query(models.ItineraryItems)
    query = query.filter(and_(models.ItineraryItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        itinerary_items_deleted = record_to_delete.to_dict()
    else:
        itinerary_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_deleted": itinerary_items_deleted},
    }
    return res
