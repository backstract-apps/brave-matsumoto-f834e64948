from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    company_name: Optional[str]=None
    industry: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    company_name: Optional[str]=None
    industry: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tenders(BaseModel):
    title: Optional[str]=None
    department: Optional[str]=None
    value_estimate: Optional[float]=None
    deadline_dt: Optional[Any]=None
    summary: Optional[str]=None


class ReadTenders(BaseModel):
    title: Optional[str]=None
    department: Optional[str]=None
    value_estimate: Optional[float]=None
    deadline_dt: Optional[Any]=None
    summary: Optional[str]=None
    class Config:
        from_attributes = True


class SavedTenders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    tender_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadSavedTenders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    tender_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AlertSubscriptions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    keywords: Optional[str]=None
    min_value: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadAlertSubscriptions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    keywords: Optional[str]=None
    min_value: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostSavedTenders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    tender_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSavedTendersId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    tender_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTenders(BaseModel):
    title: Optional[str]=None
    department: Optional[str]=None
    value_estimate: Optional[Any]=None
    deadline_dt: Optional[str]=None
    summary: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    company_name: Optional[str]=None
    industry: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    company_name: Optional[str]=None
    industry: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAlertSubscriptions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    keywords: Optional[str]=None
    min_value: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAlertSubscriptionsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    keywords: Optional[str]=None
    min_value: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTendersId(BaseModel):
    id: Union[int, float] = Field(...)
    title: Optional[str]=None
    department: Optional[str]=None
    value_estimate: Optional[Any]=None
    deadline_dt: Optional[str]=None
    summary: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetSavedTendersIdQueryParams(BaseModel):
    """Query parameter validation for get_saved_tenders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTendersIdQueryParams(BaseModel):
    """Query parameter validation for get_tenders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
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


class GetAlertSubscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for get_alert_subscriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAlertSubscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_alert_subscriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTendersIdQueryParams(BaseModel):
    """Query parameter validation for delete_tenders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSavedTendersIdQueryParams(BaseModel):
    """Query parameter validation for delete_saved_tenders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
