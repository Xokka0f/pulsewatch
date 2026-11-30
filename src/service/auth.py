from datetime import datetime, timedelta, timezone
from fastapi import HTTPException
from fastapi.security import OAuth2PasswordRequestForm

from src.repository.user_repo import UserRepository
from src.schemas.user import UserCreate, Token

from src.exceptions import AlreadyExistsError

from src.security.password import hashed_password, verify_password
from src.security.token import create_access_token, create_refresh_token

class AuthService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    async def register(self, user_data: UserCreate):
        existing = await self.user_repo.get_by_email(email=user_data.email)
        if existing:
            raise AlreadyExistsError(user_data.email, "email already registered")
        password_hash = hashed_password(password=user_data.password)
        user = await self.user_repo.create(
            email=user_data.email,
            username=user_data.username,
            password_hash=password_hash
        )
        return user

    async def login(self, user_data: OAuth2PasswordRequestForm):
        user = await self.user_repo.get_by_email(email=user_data.username)
        if not user or not verify_password(user_data.password, user.password_hash):
            raise HTTPException(status_code=401, detail="Invalid credentials")
        access_token = create_access_token(data={"sub": user_data.username})
        refresh_token = create_refresh_token(data={"sub": user_data.username})
        return Token(
            access_token=access_token,
            refresh_token=refresh_token
        )