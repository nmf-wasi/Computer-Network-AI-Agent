from typing import Any
from typing_extensions import Self

from pydantic import BaseModel, EmailStr, field_validator, ConfigDict
from datetime import date


class UserBase(BaseModel):
    """base schema for creating user"""

    first_name: str | None = None
    last_name: str | None = None
    username: str
    birth_date: date | None = None
    phone_number: str | None = None
    email: EmailStr


class UserCreate(UserBase):
    """Schema for creating user"""

    password: str

    @field_validator("username")
    @classmethod
    def validate_username(cls, username: str) -> str:
        if len(username) < 3:
            raise ValueError("Username must be at least 3 characters!")
        return username

    @field_validator("birth_date")
    @classmethod
    def validate_birth_date(cls, birth_date: date) -> date | None:
        if birth_date and birth_date > date.today():
            raise ValueError("Time travellers arent't allowed!")
        return birth_date


class UserResponse(UserBase):
    """Schema for showing an user"""

    id: int
    model_config = ConfigDict(from_attributes=True)


class UserUpdate(BaseModel):
    """Schema for updating an user"""

    first_name: str | None = None
    last_name: str | None = None
    username: str | None = None
    birth_date: str | None = None
    phone_number: str | None = None

    @field_validator("username")
    @classmethod
    def validate_username(cls, username: str) -> str:
        if len(username) < 3:
            raise ValueError("Username must be at least 3 characters!")
        return username

    @field_validator("birth_date")
    @classmethod
    def validate_birthdate(cls, birth_date: date) -> date | None:
        if birth_date and birth_date > date.today():
            raise ValueError("Future dates aren't allowed!")
        return birth_date


class LoginResponse(BaseModel):
    """Schema for showing tokens after login"""

    access_token: str
    refresh_token: str


class RefreshRequest(BaseModel):
    """Take the old refresh token as input when user tries to get a new access token"""

    refresh_token: str
