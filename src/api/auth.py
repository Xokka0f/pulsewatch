from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from src.deps import get_auth_service, CurrentUserDep

from src.service.auth import AuthService
from src.schemas.user import UserCreate, UserResponse, Token, RefreshRequest


router = APIRouter(prefix="/auth", tags=["auth"])

#may need to replace token location in the new file schemas/token.py
@router.post("/register", response_model=UserResponse)
async def register(user: UserCreate, auth_service: AuthService = Depends(get_auth_service)):
    return await auth_service.register(user)


@router.post("/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), auth_service: AuthService = Depends(get_auth_service)):
    return await auth_service.login(user_data=form_data)


@router.post("/refresh", response_model=Token)
async def refresh_access_token(token: RefreshRequest, auth_service: AuthService = Depends(get_auth_service)):
    return await auth_service.refresh(old_token_str=token.refresh_token)


@router.post("/logout")
async def logout(token: RefreshRequest, auth_service: AuthService = Depends(get_auth_service)):
    await auth_service.logout(token_str=token.refresh_token)


@router.get("/me", response_model=UserResponse)
async def get_me(user: CurrentUserDep):
    return user

