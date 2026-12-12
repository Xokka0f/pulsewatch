from typing import Literal, Optional
from pydantic import BaseModel, Field, AnyHttpUrl
from datetime import datetime

HttpMethod = Literal["GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS"]
AllowedInterval = Literal[30,60,300,900]

class MonitorCreate(BaseModel):
    name: str = Field(min_length=3)
    url: AnyHttpUrl
    method: HttpMethod = "GET"
    expected_status: int = Field(default=200)
    interval_seconds: AllowedInterval = 300
    timeout_seconds: int = Field(default=10)
    headers: dict[str, str] | None = None
    body: str | None = None


class MonitorUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=3)
    url: Optional[AnyHttpUrl] = None
    method: Optional[HttpMethod] = None
    expected_status: Optional[int] = None
    interval_seconds: Optional[AllowedInterval] = None
    timeout_seconds: Optional[int] = None
    headers: Optional[dict[str, str]] = None
    body: Optional[str] = None


class MonitorResponse(BaseModel):
    id: int
    user_id: int
    url: str
    name: str
    method: HttpMethod
    expected_status: int
    interval_seconds: int
    timeout_seconds: int
    headers: Optional[dict[str,str]] = None
    body: Optional[str] = None
    status: str
    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class PaginatedMonitorResponse(BaseModel):
    items: list[MonitorResponse]
    total: int
    limit: int
    offset: int