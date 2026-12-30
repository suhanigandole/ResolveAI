from typing import Annotated

import jwt

from fastapi import Depends, HTTPException, status

from fastapi.security import OAuth2PasswordBearer

from jwt.exceptions import InvalidTokenError

from sqlalchemy.orm import Session

from backend.app.db.database import get_db

from backend.app.models.user import User

from backend.app.core.security import (
    SECRET_KEY,
    ALGORITHM
)


oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/api/auth/login"
)


def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    db: Session = Depends(get_db)
):

    credentials_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired authentication token",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user_id = payload.get("sub")

        if user_id is None:
            raise credentials_error

        user_id = int(user_id)

    except (InvalidTokenError, ValueError, TypeError):

        raise credentials_error

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if user is None or not user.is_active:

        raise credentials_error

    return user


def require_roles(*allowed_roles):

    def role_checker(
        current_user: User = Depends(get_current_user)
    ):

        if current_user.role not in allowed_roles:

            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You do not have permission to perform this action"
            )

        return current_user

    return role_checker