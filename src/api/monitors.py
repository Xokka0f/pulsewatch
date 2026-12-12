from fastapi import APIRouter, Depends, Query
from src.deps import MonitorServiceDep,  CurrentUserDep

from src.schemas.monitor import MonitorCreate, MonitorUpdate, MonitorResponse, PaginatedMonitorResponse


router = APIRouter(prefix="/monitors", tags=["monitors"])

@router.post("/", response_model=MonitorResponse)
async def create_monitor(user: CurrentUserDep, monitor_data: MonitorCreate, monitor_service: MonitorServiceDep):
    return await monitor_service.create(user_id=user.id, data=monitor_data)

@router.get("/", response_model=PaginatedMonitorResponse)
async def get_monitors(user: CurrentUserDep, monitor_service: MonitorServiceDep, limit: int = Query(20, ge=1, le=100), offset: int = Query(0, ge=0)):
    items, total = await monitor_service.get_list(user_id=user.id, limit=limit, offset=offset)
    return PaginatedMonitorResponse(
        items=items,
        total=total,
        limit=limit,
        offset=offset
        
    )

@router.get("/{id}", response_model=MonitorResponse)
async def get_monitor(monitor_id: int, user: CurrentUserDep, monitor_service: MonitorServiceDep):
    return await monitor_service.get_one(user_id=user.id, monitor_id=monitor_id)

@router.patch("/{id}", response_model=MonitorResponse)
async def update_monitor_settings(monitor_id: int, user: CurrentUserDep, monitor_data: MonitorUpdate, monitor_service: MonitorServiceDep):
    return await monitor_service.update(user_id=user.id, monitor_id=monitor_id, data=monitor_data)

@router.delete("/{id}", status_code=204)
async def delete_monitor(monitor_id: int, user: CurrentUserDep, monitor_service: MonitorServiceDep):
    await monitor_service.delete(user_id=user.id, monitor_id=monitor_id)

@router.post("/{id}/pause", response_model=MonitorResponse)
async def pause_monitor(monitor_id: int, user: CurrentUserDep, monitor_service: MonitorServiceDep):
    return await monitor_service.pause(user_id=user.id, monitor_id=monitor_id)

@router.post("/{id}/resume", response_model=MonitorResponse)
async def resume_monitor(monitor_id: int, user: CurrentUserDep, monitor_service: MonitorServiceDep):
    return await monitor_service.resume(user_id=user.id,monitor_id=monitor_id)