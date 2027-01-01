from pydantic import BaseModel, ConfigDict, field_validator, Field


class AskRequest(BaseModel):
    question: str = Field(min_length=1, max_length=1024)


class AskResponse(BaseModel):
    found: bool
    answer: str | None = None
    top_distance: float
