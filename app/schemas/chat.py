from pydantic import BaseModel, ConfigDict, field_validator, Field


class AskRequest(BaseModel):
    question: str = Field(min_length=1, max_length=1024)


class AskResponse(BaseModel):
    answer: str | None = None
    from_notes: bool = Field(
        description="true only if the whole answer cae from the notes"
    )
    pages: list[int] = Field(
        description="page numbers cited in the answer, empty if none"
    )
