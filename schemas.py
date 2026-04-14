from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingSlots(BaseModel):
    slot_number: Optional[str]=None
    slot_type: Optional[str]=None
    status: Optional[str]=None
    hourly_rate: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadParkingSlots(BaseModel):
    slot_number: Optional[str]=None
    slot_type: Optional[str]=None
    status: Optional[str]=None
    hourly_rate: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingSessions(BaseModel):
    slot_id: Optional[Union[int, float]]=None
    license_plate: Optional[str]=None
    check_in_time_dt: Optional[Any]=None
    check_out_time_dt: Optional[Any]=None
    total_fee: Optional[float]=None


class ReadParkingSessions(BaseModel):
    slot_id: Optional[Union[int, float]]=None
    license_plate: Optional[str]=None
    check_in_time_dt: Optional[Any]=None
    check_out_time_dt: Optional[Any]=None
    total_fee: Optional[float]=None
    class Config:
        from_attributes = True


class Reservations(BaseModel):
    slot_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    start_time_dt: Optional[Any]=None
    end_time_dt: Optional[Any]=None
    status: Optional[str]=None


class ReadReservations(BaseModel):
    slot_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    start_time_dt: Optional[Any]=None
    end_time_dt: Optional[Any]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True




class PostParkingSessions(BaseModel):
    slot_id: Optional[Union[int, float]]=None
    license_plate: Optional[str]=None
    check_in_time_dt: Optional[str]=None
    check_out_time_dt: Optional[str]=None
    total_fee: Optional[Any]=None

    class Config:
        from_attributes = True



class PutParkingSessionsId(BaseModel):
    id: Union[int, float] = Field(...)
    slot_id: Optional[Union[int, float]]=None
    license_plate: Optional[str]=None
    check_in_time_dt: Optional[str]=None
    check_out_time_dt: Optional[str]=None
    total_fee: Optional[Any]=None

    class Config:
        from_attributes = True



class PostParkingSlots(BaseModel):
    slot_number: Optional[str]=None
    slot_type: Optional[str]=None
    status: Optional[str]=None
    hourly_rate: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingSlotsId(BaseModel):
    id: Union[int, float] = Field(...)
    slot_number: Optional[str]=None
    slot_type: Optional[str]=None
    status: Optional[str]=None
    hourly_rate: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReservations(BaseModel):
    slot_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    start_time_dt: Optional[str]=None
    end_time_dt: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutReservationsId(BaseModel):
    id: Union[int, float] = Field(...)
    slot_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    start_time_dt: Optional[str]=None
    end_time_dt: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetParkingSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingSlotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_slots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingSlotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_slots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReservationsIdQueryParams(BaseModel):
    """Query parameter validation for get_reservations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReservationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reservations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
