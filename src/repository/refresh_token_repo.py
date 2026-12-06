from sqlalchemy import select, update, delete
from datetime import datetime, timedelta, timezone
from src.repository.base_repo import BaseRepository
from src.models.refresh_token import RefreshToken
from uuid import UUID
from secrets import token_urlsafe
from src.config import settings

class RefreshTokenRepository(BaseRepository):
    model = RefreshToken

    async def get_by_token(self, token: str) -> RefreshToken | None:
        result = await self.session.scalars(select(self.model).where(self.model.token == token))
        return result.one_or_none()

    async def create_token(self, user_id: int, family: UUID) -> RefreshToken:
        refresh_token = self.model(
            user_id=user_id,
            token=token_urlsafe(32),
            family=family,
            expires_at=(datetime.now(tz=timezone.utc) + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS))
        )
        self.session.add(refresh_token)
        await self.session.flush()
        return refresh_token

    async def revoke(self, id: int):
        token = await self.get_by_id(id=id)
        token.is_revoked = True
        await self.session.flush()

    async def revoke_family(self, family: UUID):
        await self.session.execute(update(self.model).where(self.model.family == family).values(is_revoked = True))


    async def delete_expired(self):
        await self.session.execute(delete(self.model).where(self.model.expires_at < datetime.now(tz=timezone.utc), self.model.is_revoked==True))