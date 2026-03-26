from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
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
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_saved_tenders(request: Request, db: Session):

    query = db.query(models.SavedTenders)

    saved_tenders_all = query.all()
    saved_tenders_all = (
        [new_data.to_dict() for new_data in saved_tenders_all]
        if saved_tenders_all
        else saved_tenders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_tenders_all": saved_tenders_all},
    }
    return res


async def get_saved_tenders_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.SavedTenders)
    query = query.filter(and_(models.SavedTenders.id == id))

    saved_tenders_one = query.first()

    saved_tenders_one = (
        (
            saved_tenders_one.to_dict()
            if hasattr(saved_tenders_one, "to_dict")
            else vars(saved_tenders_one)
        )
        if saved_tenders_one
        else saved_tenders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_tenders_one": saved_tenders_one},
    }
    return res


async def post_saved_tenders(
    request: Request,
    db: Session,
    raw_data: schemas.PostSavedTenders,
):
    user_id: Union[int, float] = raw_data.user_id
    tender_id: Union[int, float] = raw_data.tender_id
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "tender_id": tender_id,
        "created_at_dt": created_at_dt,
    }
    new_saved_tenders = models.SavedTenders(**record_to_be_added)
    db.add(new_saved_tenders)
    db.commit()
    # db.refresh(new_saved_tenders)
    saved_tenders_inserted_record = new_saved_tenders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_tenders_inserted_record": saved_tenders_inserted_record},
    }
    return res


async def put_saved_tenders_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSavedTendersId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    tender_id: Union[int, float] = raw_data.tender_id
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.SavedTenders)
    query = query.filter(and_(models.SavedTenders.id == id))
    saved_tenders_edited_record = query.first()

    if saved_tenders_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "tender_id": tender_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(saved_tenders_edited_record, key, value)

        db.commit()

        # db.refresh(saved_tenders_edited_record)

        saved_tenders_edited_record = (
            saved_tenders_edited_record.to_dict()
            if hasattr(saved_tenders_edited_record, "to_dict")
            else vars(saved_tenders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_tenders_edited_record": saved_tenders_edited_record},
    }
    return res


async def get_tenders(request: Request, db: Session):

    query = db.query(models.Tenders)

    tenders_all = query.all()
    tenders_all = (
        [new_data.to_dict() for new_data in tenders_all] if tenders_all else tenders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tenders_all": tenders_all},
    }
    return res


async def get_tenders_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Tenders)
    query = query.filter(and_(models.Tenders.id == id))

    tenders_one = query.first()

    tenders_one = (
        (
            tenders_one.to_dict()
            if hasattr(tenders_one, "to_dict")
            else vars(tenders_one)
        )
        if tenders_one
        else tenders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tenders_one": tenders_one},
    }
    return res


async def post_tenders(
    request: Request,
    db: Session,
    raw_data: schemas.PostTenders,
):
    title: str = raw_data.title
    department: str = raw_data.department
    value_estimate: float = raw_data.value_estimate
    deadline_dt: str = convert_to_datetime(raw_data.deadline_dt)
    summary: str = raw_data.summary

    record_to_be_added = {
        "title": title,
        "summary": summary,
        "department": department,
        "deadline_dt": deadline_dt,
        "value_estimate": value_estimate,
    }
    new_tenders = models.Tenders(**record_to_be_added)
    db.add(new_tenders)
    db.commit()
    # db.refresh(new_tenders)
    tenders_inserted_record = new_tenders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tenders_inserted_record": tenders_inserted_record},
    }
    return res


async def get_profiles(request: Request, db: Session):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    company_name: str = raw_data.company_name
    industry: str = raw_data.industry
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "industry": industry,
        "company_name": company_name,
        "created_at_dt": created_at_dt,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    # db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    company_name: str = raw_data.company_name
    industry: str = raw_data.industry
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "industry": industry,
            "company_name": company_name,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        # db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def delete_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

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


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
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


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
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


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def get_alert_subscriptions(request: Request, db: Session):

    query = db.query(models.AlertSubscriptions)

    alert_subscriptions_all = query.all()
    alert_subscriptions_all = (
        [new_data.to_dict() for new_data in alert_subscriptions_all]
        if alert_subscriptions_all
        else alert_subscriptions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alert_subscriptions_all": alert_subscriptions_all},
    }
    return res


async def get_alert_subscriptions_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.AlertSubscriptions)
    query = query.filter(and_(models.AlertSubscriptions.id == id))

    alert_subscriptions_one = query.first()

    alert_subscriptions_one = (
        (
            alert_subscriptions_one.to_dict()
            if hasattr(alert_subscriptions_one, "to_dict")
            else vars(alert_subscriptions_one)
        )
        if alert_subscriptions_one
        else alert_subscriptions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alert_subscriptions_one": alert_subscriptions_one},
    }
    return res


async def post_alert_subscriptions(
    request: Request,
    db: Session,
    raw_data: schemas.PostAlertSubscriptions,
):
    user_id: Union[int, float] = raw_data.user_id
    keywords: str = raw_data.keywords
    min_value: float = raw_data.min_value
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "keywords": keywords,
        "min_value": min_value,
        "created_at_dt": created_at_dt,
    }
    new_alert_subscriptions = models.AlertSubscriptions(**record_to_be_added)
    db.add(new_alert_subscriptions)
    db.commit()
    # db.refresh(new_alert_subscriptions)
    alert_subscriptions_inserted_record = new_alert_subscriptions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "alert_subscriptions_inserted_record": alert_subscriptions_inserted_record
        },
    }
    return res


async def put_alert_subscriptions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAlertSubscriptionsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    keywords: str = raw_data.keywords
    min_value: float = raw_data.min_value
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AlertSubscriptions)
    query = query.filter(and_(models.AlertSubscriptions.id == id))
    alert_subscriptions_edited_record = query.first()

    if alert_subscriptions_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "keywords": keywords,
            "min_value": min_value,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(alert_subscriptions_edited_record, key, value)

        db.commit()

        # db.refresh(alert_subscriptions_edited_record)

        alert_subscriptions_edited_record = (
            alert_subscriptions_edited_record.to_dict()
            if hasattr(alert_subscriptions_edited_record, "to_dict")
            else vars(alert_subscriptions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "alert_subscriptions_edited_record": alert_subscriptions_edited_record
        },
    }
    return res


async def delete_alert_subscriptions_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.AlertSubscriptions)
    query = query.filter(and_(models.AlertSubscriptions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        alert_subscriptions_deleted = record_to_delete.to_dict()
    else:
        alert_subscriptions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alert_subscriptions_deleted": alert_subscriptions_deleted},
    }
    return res


async def put_tenders_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTendersId,
):
    id: Union[int, float] = raw_data.id
    title: str = raw_data.title
    department: str = raw_data.department
    value_estimate: float = raw_data.value_estimate
    deadline_dt: str = convert_to_datetime(raw_data.deadline_dt)
    summary: str = raw_data.summary

    query = db.query(models.Tenders)
    query = query.filter(and_(models.Tenders.id == id))
    tenders_edited_record = query.first()

    if tenders_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "summary": summary,
            "department": department,
            "deadline_dt": deadline_dt,
            "value_estimate": value_estimate,
        }.items():
            setattr(tenders_edited_record, key, value)

        db.commit()

        # db.refresh(tenders_edited_record)

        tenders_edited_record = (
            tenders_edited_record.to_dict()
            if hasattr(tenders_edited_record, "to_dict")
            else vars(tenders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tenders_edited_record": tenders_edited_record},
    }
    return res


async def delete_tenders_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Tenders)
    query = query.filter(and_(models.Tenders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tenders_deleted = record_to_delete.to_dict()
    else:
        tenders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tenders_deleted": tenders_deleted},
    }
    return res


async def delete_saved_tenders_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.SavedTenders)
    query = query.filter(and_(models.SavedTenders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        saved_tenders_deleted = record_to_delete.to_dict()
    else:
        saved_tenders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_tenders_deleted": saved_tenders_deleted},
    }
    return res
