from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models.users import User
from app.security.tokens import decode_token
from app.config.enums import UserRole
import jwt

oAuth2_scheme = OAuth2PasswordBearer(tokenUrl="api/users/login")


def get_current_user(
    token: str = Depends(oAuth2_scheme), db: Session = Depends(get_db)
) -> User:
    """take the jwt and returns it's user"""
    # creating a credential exception, we will creat that in a var
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Couldn't validate credentials!",
        headers={"WWW-Authenticate": "Bearer"},  # optional
        # tells the client how to authenticate. The HTTP spec says a 401 response must include a WWW-Authenticate header, and Bearer means "send a token like this":
        # Authorization: Bearer <your_jwt>
    )
    # verify the token (signature, expiry, type)
    try:
        payload = decode_token(token)  # we did this in tokens.py
    except jwt.InvalidTokenError:
        raise credentials_exception  # bad or expired token: 401

    username = payload["sub"]  # get the username from the token
    user = db.execute(
        select(User).where(User.username == username)
    ).scalar_one_or_none()  # look up the user in the db

    if user is None:  # reject if the user doesn't exist
        raise credentials_exception
    return user  # return the authenticated user


def require_role(*allowed_roles: UserRole):
    """takes the required roles, finds the current user, checks if the current user has the rerquired roles, returns the user if current user has those roles, else raises Exceptions as forbidden"""

    # wrapper func
    def role_checker(current_user: User = Depends(get_current_user)) -> User:
        if current_user.user_role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You do not have permission to perform this action",
            )
        return current_user

    return role_checker


# *allowed_roles -> u can send multiple roles while calling the func
