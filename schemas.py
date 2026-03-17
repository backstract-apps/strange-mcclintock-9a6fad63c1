from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Categories(BaseModel):
    category_name: str


class ReadCategories(BaseModel):
    category_name: str
    class Config:
        from_attributes = True


class Expenses(BaseModel):
    group_id: int
    user_id: int
    category_id: int
    amount: Any
    expense_date: datetime.date
    note: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadExpenses(BaseModel):
    group_id: int
    user_id: int
    category_id: int
    amount: Any
    expense_date: datetime.date
    note: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class UserGroups(BaseModel):
    group_name: str
    created_by: Optional[Union[int, float]]=None
    created_at: Optional[datetime.time]=None


class ReadUserGroups(BaseModel):
    group_name: str
    created_by: Optional[Union[int, float]]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    name: str
    email: Optional[str]=None
    password: str
    created_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    name: str
    email: Optional[str]=None
    password: str
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class GroupMembers(BaseModel):
    group_id: int
    user_id: int
    role: Optional[Any]=None


class ReadGroupMembers(BaseModel):
    group_id: int
    user_id: int
    role: Optional[Any]=None
    class Config:
        from_attributes = True


class Notes(BaseModel):
    group_id: int
    user_id: int
    note_text: str
    created_at: Optional[datetime.time]=None


class ReadNotes(BaseModel):
    group_id: int
    user_id: int
    note_text: str
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Reminders(BaseModel):
    group_id: int
    title: Optional[str]=None
    due_date: datetime.date
    amount: Optional[Any]=None
    status: Optional[Any]=None


class ReadReminders(BaseModel):
    group_id: int
    title: Optional[str]=None
    due_date: datetime.date
    amount: Optional[Any]=None
    status: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    name: str = Field(..., max_length=100)
    email: Optional[str]=None
    password: str = Field(..., max_length=255)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersUserId(BaseModel):
    user_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=100)
    email: Optional[str]=None
    password: str = Field(..., max_length=255)
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True
