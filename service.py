from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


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


async def get_parking_sessions(request: Request, db: Session):

    query = db.query(models.ParkingSessions)

    parking_sessions_all = query.all()
    parking_sessions_all = (
        [new_data.to_dict() for new_data in parking_sessions_all]
        if parking_sessions_all
        else parking_sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_sessions_all": parking_sessions_all},
    }
    return res


async def get_parking_sessions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ParkingSessions)
    query = query.filter(and_(models.ParkingSessions.id == id))

    parking_sessions_one = query.first()

    parking_sessions_one = (
        (
            parking_sessions_one.to_dict()
            if hasattr(parking_sessions_one, "to_dict")
            else vars(parking_sessions_one)
        )
        if parking_sessions_one
        else parking_sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_sessions_one": parking_sessions_one},
    }
    return res


async def post_parking_sessions(
    request: Request,
    db: Session,
    raw_data: schemas.PostParkingSessions,
):
    slot_id: Union[int, float] = raw_data.slot_id
    license_plate: str = raw_data.license_plate
    check_in_time_dt: str = convert_to_datetime(raw_data.check_in_time_dt)
    check_out_time_dt: str = convert_to_datetime(raw_data.check_out_time_dt)
    total_fee: float = raw_data.total_fee

    record_to_be_added = {
        "slot_id": slot_id,
        "total_fee": total_fee,
        "license_plate": license_plate,
        "check_in_time_dt": check_in_time_dt,
        "check_out_time_dt": check_out_time_dt,
    }
    new_parking_sessions = models.ParkingSessions(**record_to_be_added)
    db.add(new_parking_sessions)
    db.commit()
    db.refresh(new_parking_sessions)
    parking_sessions_inserted_record = new_parking_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_sessions_inserted_record": parking_sessions_inserted_record},
    }
    return res


async def put_parking_sessions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutParkingSessionsId,
):
    id: Union[int, float] = raw_data.id
    slot_id: Union[int, float] = raw_data.slot_id
    license_plate: str = raw_data.license_plate
    check_in_time_dt: str = convert_to_datetime(raw_data.check_in_time_dt)
    check_out_time_dt: str = convert_to_datetime(raw_data.check_out_time_dt)
    total_fee: float = raw_data.total_fee

    query = db.query(models.ParkingSessions)
    query = query.filter(and_(models.ParkingSessions.id == id))
    parking_sessions_edited_record = query.first()

    if parking_sessions_edited_record:
        for key, value in {
            "id": id,
            "slot_id": slot_id,
            "total_fee": total_fee,
            "license_plate": license_plate,
            "check_in_time_dt": check_in_time_dt,
            "check_out_time_dt": check_out_time_dt,
        }.items():
            setattr(parking_sessions_edited_record, key, value)

        db.commit()

        db.refresh(parking_sessions_edited_record)

        parking_sessions_edited_record = (
            parking_sessions_edited_record.to_dict()
            if hasattr(parking_sessions_edited_record, "to_dict")
            else vars(parking_sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_sessions_edited_record": parking_sessions_edited_record},
    }
    return res


async def delete_parking_sessions_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ParkingSessions)
    query = query.filter(and_(models.ParkingSessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_sessions_deleted = record_to_delete.to_dict()
    else:
        parking_sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_sessions_deleted": parking_sessions_deleted},
    }
    return res


async def get_parking_slots(request: Request, db: Session):

    query = db.query(models.ParkingSlots)

    parking_slots_all = query.all()
    parking_slots_all = (
        [new_data.to_dict() for new_data in parking_slots_all]
        if parking_slots_all
        else parking_slots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_slots_all": parking_slots_all},
    }
    return res


async def get_parking_slots_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ParkingSlots)
    query = query.filter(and_(models.ParkingSlots.id == id))

    parking_slots_one = query.first()

    parking_slots_one = (
        (
            parking_slots_one.to_dict()
            if hasattr(parking_slots_one, "to_dict")
            else vars(parking_slots_one)
        )
        if parking_slots_one
        else parking_slots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_slots_one": parking_slots_one},
    }
    return res


async def post_parking_slots(
    request: Request,
    db: Session,
    raw_data: schemas.PostParkingSlots,
):
    slot_number: str = raw_data.slot_number
    slot_type: str = raw_data.slot_type
    status: str = raw_data.status
    hourly_rate: float = raw_data.hourly_rate
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "slot_type": slot_type,
        "hourly_rate": hourly_rate,
        "slot_number": slot_number,
        "created_at_dt": created_at_dt,
    }
    new_parking_slots = models.ParkingSlots(**record_to_be_added)
    db.add(new_parking_slots)
    db.commit()
    db.refresh(new_parking_slots)
    parking_slots_inserted_record = new_parking_slots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_slots_inserted_record": parking_slots_inserted_record},
    }
    return res


async def put_parking_slots_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutParkingSlotsId,
):
    id: Union[int, float] = raw_data.id
    slot_number: str = raw_data.slot_number
    slot_type: str = raw_data.slot_type
    status: str = raw_data.status
    hourly_rate: float = raw_data.hourly_rate
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ParkingSlots)
    query = query.filter(and_(models.ParkingSlots.id == id))
    parking_slots_edited_record = query.first()

    if parking_slots_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "slot_type": slot_type,
            "hourly_rate": hourly_rate,
            "slot_number": slot_number,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(parking_slots_edited_record, key, value)

        db.commit()

        db.refresh(parking_slots_edited_record)

        parking_slots_edited_record = (
            parking_slots_edited_record.to_dict()
            if hasattr(parking_slots_edited_record, "to_dict")
            else vars(parking_slots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_slots_edited_record": parking_slots_edited_record},
    }
    return res


async def delete_parking_slots_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ParkingSlots)
    query = query.filter(and_(models.ParkingSlots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_slots_deleted = record_to_delete.to_dict()
    else:
        parking_slots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_slots_deleted": parking_slots_deleted},
    }
    return res


async def get_reservations(request: Request, db: Session):

    query = db.query(models.Reservations)

    reservations_all = query.all()
    reservations_all = (
        [new_data.to_dict() for new_data in reservations_all]
        if reservations_all
        else reservations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_all": reservations_all},
    }
    return res


async def get_reservations_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Reservations)
    query = query.filter(and_(models.Reservations.id == id))

    reservations_one = query.first()

    reservations_one = (
        (
            reservations_one.to_dict()
            if hasattr(reservations_one, "to_dict")
            else vars(reservations_one)
        )
        if reservations_one
        else reservations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_one": reservations_one},
    }
    return res


async def post_reservations(
    request: Request,
    db: Session,
    raw_data: schemas.PostReservations,
):
    slot_id: Union[int, float] = raw_data.slot_id
    user_id: Union[int, float] = raw_data.user_id
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    end_time_dt: str = convert_to_datetime(raw_data.end_time_dt)
    status: str = raw_data.status

    record_to_be_added = {
        "status": status,
        "slot_id": slot_id,
        "user_id": user_id,
        "end_time_dt": end_time_dt,
        "start_time_dt": start_time_dt,
    }
    new_reservations = models.Reservations(**record_to_be_added)
    db.add(new_reservations)
    db.commit()
    db.refresh(new_reservations)
    reservations_inserted_record = new_reservations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_inserted_record": reservations_inserted_record},
    }
    return res


async def put_reservations_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutReservationsId,
):
    id: Union[int, float] = raw_data.id
    slot_id: Union[int, float] = raw_data.slot_id
    user_id: Union[int, float] = raw_data.user_id
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    end_time_dt: str = convert_to_datetime(raw_data.end_time_dt)
    status: str = raw_data.status

    query = db.query(models.Reservations)
    query = query.filter(and_(models.Reservations.id == id))
    reservations_edited_record = query.first()

    if reservations_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "slot_id": slot_id,
            "user_id": user_id,
            "end_time_dt": end_time_dt,
            "start_time_dt": start_time_dt,
        }.items():
            setattr(reservations_edited_record, key, value)

        db.commit()

        db.refresh(reservations_edited_record)

        reservations_edited_record = (
            reservations_edited_record.to_dict()
            if hasattr(reservations_edited_record, "to_dict")
            else vars(reservations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_edited_record": reservations_edited_record},
    }
    return res


async def delete_reservations_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Reservations)
    query = query.filter(and_(models.Reservations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reservations_deleted = record_to_delete.to_dict()
    else:
        reservations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_deleted": reservations_deleted},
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
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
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
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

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


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJhaXNod2luZGVyOTBAeW9wbWFpbC5jb20iLCAidXNlcl9pZCI6ICJkOWZlOTlmODQxM2I0YTM5YjUwNTYwNTZmNTk0ZjIxNSIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTAxIiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICJjeXZ2dnV2dXUiLCAic2lnbnVwX3F1ZXN0aW9uIjogMCwgInRva2VuX2xpbWl0IjogbnVsbCwgInRva2VuX3R5cGUiOiAiYWNjZXNzIiwgImV4cCI6IDE3NzY3NjUwNjcsICJleHBpcnlfdGltZSI6IDE3NzY3NjUwNjd92qTuh2z3Zk2Vat7HxaEwLUZLsBQCsf28go3hLih4kH1GFRXltxDCIhu_vk4qJSLmiMptre5BEPfc7nB3LZrNBQ",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://api.beemerbenzbentley.site/sigma/api/v1/sso/auth/google/login?collection_id=coll_b255a74f95a34f0186a80dd9366730c2",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """vNpeDxcd0f0lU66oBxI7S_LD7yyNRrst1TziD_EIfVg="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization").replace("Bearer ", "")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """vNpeDxcd0f0lU66oBxI7S_LD7yyNRrst1TziD_EIfVg=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """vNpeDxcd0f0lU66oBxI7S_LD7yyNRrst1TziD_EIfVg="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
