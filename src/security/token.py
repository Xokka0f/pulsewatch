from jose import jwt
from datetime import datetime, timezone, timedelta
from src.config import settings


def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    to_encode['exp'] = datetime.now(tz=timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return jwt.encode(to_encode,settings.SECRET_KEY, algorithm=settings.ALGORITHM)
