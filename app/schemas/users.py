from pydantic import (
    BaseModel,
    EmailStr,
    field_validator,
    ConfigDict,
    Field,
    AfterValidator,
)
from datetime import date
from typing import Annotated


def not_in_future(value: date) -> date:
    if value > date.today():
        raise ValueError("Birth date can't be in the future!")
    return value


# reusable types: define the rule once, use it everywhere
Username = Annotated[str, Field(min_length=3)]
BirthDate = Annotated[date, AfterValidator(not_in_future)]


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
    username: Username
    birth_date: BirthDate | None = None


class UserResponse(UserBase):
    """Schema for showing an user"""

    id: int
    model_config = ConfigDict(from_attributes=True)


class UserUpdate(BaseModel):
    """Schema for updating an user"""

    first_name: str | None = None
    last_name: str | None = None
    username: Username | None = None
    birth_date: BirthDate | None = None
    phone_number: str | None = None
    email: EmailStr|None=None

    # these can be left out, but can't be set to null
    @field_validator("username", "email")
    @classmethod
    def not_null(cls, value):
        if value is None:
            raise ValueError("This field can't be null")
        return value
