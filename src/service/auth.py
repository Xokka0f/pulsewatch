from fastapi.security import OAuth2PasswordRequestForm

from uuid import uuid4

from datetime import datetime, timezone

from src.repository.user_repo import UserRepository
from src.repository.refresh_token_repo import RefreshTokenRepository
from src.schemas.user import UserCreate, Token

from src.exceptions import AlreadyExistsError, InvalidCredentialsError

from src.security.password import hashed_password, verify_password
from src.security.token import create_access_token

class AuthService:
    def __init__(self, user_repo: UserRepository, refresh_token_repo: RefreshTokenRepository):
        self.user_repo = user_repo
        self.refresh_token_repo = refresh_token_repo

    async def register(self, user_data: UserCreate):
        existing = await self.user_repo.get_by_email(email=user_data.email)
        if existing:
            raise AlreadyExistsError("email already registered")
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
            raise InvalidCredentialsError()
        access_token = create_access_token(data={"sub": user_data.username})
        refresh_token = await self.refresh_token_repo.create_token(user_id=user.id, family=uuid4())
        return Token(
            access_token=access_token,
            refresh_token=refresh_token.token
        )

    async def refresh(self, old_token_str: str) -> Token:
        old_token = await self.refresh_token_repo.get_by_token(token=old_token_str)

        if not old_token:
            raise InvalidCredentialsError()
        
        if old_token.is_revoked:
            await self.refresh_token_repo.revoke_family(old_token.family)
            raise InvalidCredentialsError()

        if old_token.expires_at < datetime.now(tz=timezone.utc):
            raise InvalidCredentialsError()

        await self.refresh_token_repo.revoke(old_token.id)
        new_token = await self.refresh_token_repo.create_token(
            user_id=old_token.user_id,
            family=old_token.family
        )

        user = await self.user_repo.get_by_id(id=old_token.user_id)

        access_token = create_access_token(data={"sub": user.email})
        return Token(
            access_token=access_token, 
            refresh_token=new_token.token
        )

    async def logout(self, token_str: str):
        token = await self.refresh_token_repo.get_by_token(token=token_str)
        if token:
            await self.refresh_token_repo.revoke(token.id)