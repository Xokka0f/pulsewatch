from jose import jwt, JWTError
from typing import Annotated
from src.models.user import User
from src.config import settings
from src.service.auth import AuthService
from src.service.monitor_service import MonitorService
from src.repository.monitor_repo import MonitorRepository
from src.repository.user_repo import UserRepository
from src.repository.refresh_token_repo import RefreshTokenRepository
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

engine = create_async_engine(url=settings.DATABASE_URL)
session_maker = async_sessionmaker(engine, expire_on_commit=False)

oauth_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

async def get_session():
    async with session_maker() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise

        
def get_auth_service(session: AsyncSession = Depends(get_session)) -> AuthService:
    return AuthService(UserRepository(session),RefreshTokenRepository(session))

async def get_current_user(token: str = Depends(oauth_scheme), session: AsyncSession = Depends(get_session)) -> User:
    try:
        email = jwt.decode(token,settings.SECRET_KEY, [settings.ALGORITHM]).get('sub')
    except JWTError:
        email = None
    user = await UserRepository(session).get_by_email(email) if email else None
    if user is  None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"}
        )
    return user


async def get_monitor_service(session: AsyncSession = Depends(get_session)) -> MonitorService:
    return MonitorService(MonitorRepository(session), UserRepository(session))


CurrentUserDep = Annotated[User, Depends(get_current_user)]
AuthServiceDep = Annotated[AuthService, Depends(get_auth_service)]
MonitorServiceDep = Annotated[MonitorService, Depends(get_monitor_service)]
SessionDep = Annotated[AsyncSession, Depends(get_session)]