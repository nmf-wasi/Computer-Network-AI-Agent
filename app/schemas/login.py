from pydantic import BaseModel


class LoginResponse(BaseModel):
    """Schema for showing tokens after login"""

    access_token: str
    refresh_token: str


class RefreshRequest(BaseModel):
    """Take the old refresh token as input when user tries to get a new access token"""

    refresh_token: str
