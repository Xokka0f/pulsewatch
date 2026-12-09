from src.repository.monitor_repo import MonitorRepository
from src.schemas.monitor import MonitorCreate, MonitorUpdate
from src.models.monitor import Monitor

from src.enums import MonitorStatus

from src.exceptions import LimitExceededError, PermissionDeniedError, NotFoundError

MAX_MONITORS_PER_USER = 50

class MonitorService:
    def __init__(self, monitor_repo: MonitorRepository):
        self.monitor_repo = monitor_repo

    async def create(self, user_id: int, data: MonitorCreate) -> Monitor:
        monitors_count = await self.monitor_repo.count_user_monitors(user_id=user_id)
        if monitors_count >= MAX_MONITORS_PER_USER:
            raise LimitExceededError(
                f"Monitor limit reached ({MAX_MONITORS_PER_USER} per user)"
            )
        payload = data.model_dump(mode="json")
        return await self.monitor_repo.create(**payload, user_id=user_id)

    async def get_list(self, user_id: int, limit: int, offset: int) -> tuple[list[Monitor], int]:
        items = await self.monitor_repo.get_user_monitors(user_id=user_id, limit=limit, offset=offset)
        total = await self.monitor_repo.count_user_monitors(user_id=user_id)
        return items, total

    async def get_one(self, user_id: int, monitor_id: int) -> Monitor:
        monitor = await self._get_user_monitor(user_id=user_id, monitor_id=monitor_id)
        return monitor

    async def update(self, user_id: int, monitor_id: int, data: MonitorUpdate) -> Monitor:
        await self._get_user_monitor(user_id=user_id, monitor_id=monitor_id)
        update_monitor = await self.monitor_repo.update(id=monitor_id, **data.model_dump(exclude_none=True))
        return update_monitor

    async def delete(self, user_id: int, monitor_id: int) -> None:
        await self._get_user_monitor(user_id=user_id, monitor_id=monitor_id)
        await self.monitor_repo.delete(id=monitor_id)


    async def pause(self, user_id: int, monitor_id: int) -> Monitor:
        await self._get_user_monitor(user_id=user_id, monitor_id=monitor_id)
        return await self.monitor_repo.update(id=monitor_id, status=MonitorStatus.PAUSED.value)

    async def resume(self, user_id: int, monitor_id: int) -> Monitor:
        await self._get_user_monitor(user_id=user_id, monitor_id=monitor_id)
        return await self.monitor_repo.update(id=monitor_id, status=MonitorStatus.PENDING.value)

    async def _get_user_monitor(self, user_id: int, monitor_id: int) -> Monitor:
        monitor = await self.monitor_repo.get_by_id(id=monitor_id)
        if not monitor:
            raise NotFoundError()
        if monitor.user_id != user_id:
            raise PermissionDeniedError()
        return monitor